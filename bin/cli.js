#!/usr/bin/env node
// Installs the capgemini-decks skill into Claude, GitHub Copilot, Codex, OpenCode and any Agent Skills tool.
//   npx capgemini-decks                 interactive menu
//   npx capgemini-decks claude codex    personal install
//   npx capgemini-decks all --project   into the current folder
//   npx capgemini-decks all --deps      also pip-install the Python requirements
//   npx capgemini-decks --list | --uninstall | --dest <folder> | --link
"use strict";
const fs = require("fs");
const os = require("os");
const path = require("path");
const readline = require("readline");
const { spawnSync } = require("child_process");

const NAME = "capgemini-decks";
const SRC = path.join(__dirname, "..", "skills", NAME);
const HOME = os.homedir();
const CODEX_HOME = process.env.CODEX_HOME || path.join(HOME, ".codex");
const USER = {
  claude: path.join(HOME, ".claude", "skills"),
  copilot: path.join(HOME, ".copilot", "skills"),
  codex: path.join(CODEX_HOME, "skills"),
  opencode: path.join(HOME, ".config", "opencode", "skills"),
  agents: path.join(HOME, ".agents", "skills"),
};
const PROJECT = {
  claude: ".claude/skills",
  copilot: ".github/skills",
  codex: ".agents/skills",
  opencode: ".opencode/skills",
  agents: ".agents/skills",
};
const LABEL = {
  claude: "Claude Code",
  copilot: "GitHub Copilot",
  codex: "OpenAI Codex",
  opencode: "OpenCode",
  agents: "Generic (.agents/skills)",
};

const args = process.argv.slice(2);
const flag = (f) => args.includes(f);
const destIdx = args.indexOf("--dest");
const customDest = destIdx >= 0 ? args[destIdx + 1] : null;
const tools = args.filter((a, i) => !a.startsWith("--") && !(destIdx >= 0 && i === destIdx + 1));

function pythonCmd() {
  for (const c of ["python3", "python", "py"]) {
    const r = spawnSync(c, ["--version"], { encoding: "utf8" });
    if (r.status === 0) return c;
  }
  return null;
}

function copySkill(root, link) {
  const dest = path.join(root, NAME);
  fs.rmSync(dest, { recursive: true, force: true });
  fs.mkdirSync(root, { recursive: true });
  if (link) {
    fs.symlinkSync(SRC, dest, "junction");
  } else {
    fs.cpSync(SRC, dest, { recursive: true, filter: (s) => !/__pycache__|\.pyc$|\.DS_Store$/.test(s) });
  }
  return dest;
}

function ask(q) {
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  return new Promise((res) => rl.question(q, (a) => { rl.close(); res(a); }));
}

async function main() {
  if (flag("--list") || flag("-h") || flag("--help")) {
    console.log("Tool".padEnd(26), "Personal".padEnd(48), "Project (--project)");
    for (const k of Object.keys(LABEL)) console.log(LABEL[k].padEnd(26), USER[k].padEnd(48), PROJECT[k]);
    console.log("\nUsage: npx capgemini-decks [claude copilot codex opencode agents | all] [--project] [--dest <folder>] [--deps] [--link] [--uninstall]");
    return 0;
  }
  if (!fs.existsSync(path.join(SRC, "SKILL.md"))) {
    console.error("Skill folder not found inside the package: " + SRC);
    return 1;
  }
  let chosen = tools.includes("all") ? Object.keys(LABEL) : tools.filter((t) => LABEL[t]);
  const bad = tools.filter((t) => !LABEL[t] && t !== "all");
  if (bad.length) { console.error("Unknown tool(s): " + bad.join(", ") + " (use --list)"); return 1; }
  if (!chosen.length && !customDest) {
    const keys = Object.keys(LABEL);
    console.log("Where do you want to install the skill?");
    keys.forEach((k, i) => console.log(`  ${i + 1}. ${LABEL[k].padEnd(26)} ${USER[k]}`));
    console.log(`  ${keys.length + 1}. All of the above`);
    const raw = await ask("Numbers separated by commas (e.g. 1,3): ");
    const pick = raw.split(",").map((x) => parseInt(x.trim(), 10)).filter((n) => n > 0);
    chosen = pick.includes(keys.length + 1) ? keys : pick.filter((n) => n <= keys.length).map((n) => keys[n - 1]);
  }
  const dests = [];
  const seen = new Set();
  if (customDest) dests.push(["custom", path.resolve(customDest.replace(/^~/, HOME))]);
  for (const t of chosen) {
    const d = flag("--project") ? path.resolve(process.cwd(), PROJECT[t]) : USER[t];
    if (!seen.has(d)) { seen.add(d); dests.push([t, d]); }
  }
  if (!dests.length) { console.log("Nothing selected."); return 1; }

  for (const [t, root] of dests) {
    if (flag("--uninstall")) {
      const d = path.join(root, NAME);
      const had = fs.existsSync(d);
      fs.rmSync(d, { recursive: true, force: true });
      console.log(`[${had ? "removed" : "not found"}] ${t}: ${d}`);
    } else {
      console.log(`[ok] ${LABEL[t] || t}: ${copySkill(root, flag("--link"))}`);
    }
  }
  if (flag("--uninstall")) return 0;

  const py = pythonCmd();
  if (!py) {
    console.log("\n[warn] Python 3.9+ was not found. The skill needs it to build the .pptx files: https://www.python.org/downloads/");
    return 0;
  }
  if (flag("--deps")) {
    console.log("\nInstalling Python requirements...");
    spawnSync(py, ["-m", "pip", "install", "-r", path.join(SRC, "scripts", "requirements.txt")], { stdio: "inherit" });
  }
  console.log("\nEnvironment check:");
  spawnSync(py, [path.join(SRC, "scripts", "setup_check.py")], { stdio: "inherit" });
  console.log("\nDone. Restart your tool and ask: 'Hazme una oferta de Capgemini sobre ...'");
  return 0;
}

main().then((c) => process.exit(c)).catch((e) => { console.error(e.message); process.exit(1); });
