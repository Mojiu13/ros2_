"""Check V3's Markdown navigation and course invariants using only Python 3."""
from graphlib import TopologicalSorter
from pathlib import Path
import re
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
BRANCH = "main"
docs = {p.relative_to(ROOT).as_posix(): p.read_text(encoding="utf-8")
        for p in ROOT.rglob("*.md")
        if p.relative_to(ROOT).parts[0] in ("core", "projects", "docs", "electives", "prompts")
        or p.parent == ROOT}
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


def field(pattern, body, label):
    hits = re.findall(pattern, body, re.M)
    check(len(hits) == 1, f"{label}: {hits}")
    return hits[0] if hits else ""


# This repository uses inline Markdown links and simple ASCII heading anchors.
edges = {name: set() for name in docs}
links = 0
for name, body in docs.items():
    for href in re.findall(r'\[[^\]\n]*\]\(([^)\n]+)\)', body):
        if href.startswith(("https://", "http://", "mailto:")):
            continue
        path, _, anchor = unquote(href).partition("#")
        dest = (ROOT / name).parent / path if path else ROOT / name
        target = dest.resolve().relative_to(ROOT).as_posix()
        links += 1
        check(target in docs or (ROOT / target).is_file(), f"{name}: missing {href}")
        if target in docs:
            edges[name].add(target)
        if anchor:
            headings = re.findall(r"^#+ (.+)$", docs.get(target, ""), re.M)
            check(anchor in [h.lower().replace(" ", "-") for h in headings],
                  f"{name}: invalid anchor {href}")
seen = set()
queue = ["README.md"]
while queue:
    doc = queue.pop()
    if doc not in seen:
        seen.add(doc)
        queue.extend(edges[doc] - seen)
check(seen == set(docs), f"unreachable: {set(docs) - seen}")

modules = {Path(k).stem: v for k, v in docs.items() if k.startswith("core/modules/")}
base = set("E1 R2 M3 C4 P5 T6".split())
check(set(modules) == base | {"J0", "A7", "I8", "D9"}, "module inventory")
rows = re.findall(r'^\| \[(\w+)\]\(modules/(\w+)\.md\) \| (.*?) \| (\d+)–(\d+) \|',
                  docs["core/INDEX.md"], re.M)
check(len(rows) == len(modules) and {r[0] for r in rows} == set(modules), "index IDs")
deps, hours = {}, {}
for key, filename, prereq, low, high in rows:
    body = modules[key]
    check(key == filename and body.startswith(f"# {key} · "), f"{key}: ID/title")
    check(prereq == field(r"^前置：(.+)$", body, key), f"{key}: prerequisites")
    check("**目标**" in body and "**验收与后续**" in body and "后移" in body,
          f"{key}: teaching sections")
    deps[key] = set() if prereq == "无" else set(prereq.split("、"))
    check(deps[key] <= set(modules), f"{key}: missing prerequisite")
    if key in base:
        check(deps[key] <= base, f"{key}: specialization leaked")
        check(not re.search("因时|RH56|I8|A7|electives/", body), f"{key}: targeting")
    hours[key] = (int(low), int(high))
list(TopologicalSorter(deps).static_order())
check(not deps["E1"] and deps["P5"] == deps["T6"] == deps["A7"] == deps["I8"] == {"C4"},
      "entry or parallel dependencies")
for group, expected in [(base | {"J0"}, "38–78"), (base - {"P5", "T6"} | {"J0"}, "24–48")]:
    budget = "–".join(str(sum(hours[key][i] for key in group)) for i in (0, 1))
    check(budget == expected and budget in docs["core/INDEX.md"], f"budget: {budget}")

opts = re.findall(r'^\| \[([XFQ]\d+)\]\((\w+\.md)#(\w+)\)', docs["electives/INDEX.md"], re.M)
opt_ids = [item[0] for item in opts]
check(len(set(opt_ids)) == len(opts) == 10, "elective index")
for key, src, anchor in opts:
    body = docs["electives/" + src]
    parts = body.split("## " + key + "\n")
    check(len(parts) == 2 and key.lower() == anchor, f"elective {key}")
    if len(parts) == 2:
        section = parts[1].split("\n## ")[0]
        check(all(word in section for word in ("建议", "1. ", "2. ", "**自测**")), key)
status = docs["LEARNING_STATUS.md"]
current = field(r"^- 当前模块：(\w+)$", status, "current module")
check(current in modules, "invalid module pointer")
state = field(r"^- 状态：(.+)$", status, "state")
check(state in {"未开始", "进行中", "已验证", "待复验"}, "invalid state")
check(state != "已验证" or "暂无 V3 记录" not in status, "missing evidence")
prompts = re.findall(r"~~~text\n(.*?)\n~~~", docs["prompts/START.md"], re.S)
check(len(prompts) == 4 and all(f"的 {BRANCH} 分支" in p and "Mojiu13/ros2_" in p for p in prompts),
      "prompt branch")
for p in prompts:
    for path in re.findall(r"[a-zA-Z0-9_/]+\.md", p):
        check(path in docs, f"prompt: {path}")
protocol = docs["prompts/TEACHING_PROTOCOL.md"]
routes = re.findall(r"^\| ([A-Z]\d+) \|", protocol, re.M)
check(len(routes) == len(modules) and set(routes) == set(modules), "tool coverage")
for tool in ("ros2-course-runs", "ros2-dev-toolbox", "robotics-visual-lab", "ros2-fault-lab"):
    check(tool in protocol, f"missing course tool: {tool}")
check("prompts/MASTER_CONTROL.md" in docs["AGENTS.md"]
      and "TEACHING_PROTOCOL.md" in docs["prompts/MASTER_CONTROL.md"], "learning entry")
requirements = re.findall(r"^\| (REQ-\d+) ", docs["projects/CELL.md"], re.M)
check(requirements == [f"REQ-{i}" for i in range(1, 6)], "project requirements")
cases = re.findall(r"^\| (TC-\d+) ", docs["projects/TESTS.md"], re.M)
check(cases == [f"TC-{i}" for i in range(1, 11)], "test plan")
ids = re.findall(r"^\| ((?:职责|资格)\d+) ", docs["docs/ROLE.md"], re.M)
check(ids == [f"职责{i}" for i in range(1, 7)] + [f"资格{i}" for i in range(1, 6)], "JD")
for name, body in docs.items():
    if name in ("AUDIT.md", "prompts/V3_CURRICULUM_REFACTOR.md"):
        continue
    check(not re.search(r"MODULE_REPORT|DLC LOCK|DELIVERY-01|ENV-01|undefined|TODO", body),
          f"{name}: obsolete instructions or placeholder")
    for tok in re.findall(r"(?<![A-Za-z0-9])(?:[ERMCPTAJIDFXQ]\d+|TC-\d+)(?![A-Za-z0-9])", body):
        check(tok in modules or tok in opt_ids or tok in cases or tok in {"R0", "M0", "X11"},
              f"{name}: unknown ID {tok}")
if errors:
    raise SystemExit("\n".join(errors))
print(f"OK {len(docs)} Markdown files, {links} internal links, {len(seen)} reachable")
print(f"OK {len(modules)} modules, acyclic dependencies, budgets, {len(opts)} electives")
print(f"OK {len(ids)} JD rows, {len(cases)} test designs, {len(prompts)} prompts, {current} {state}")
