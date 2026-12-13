import re, pathlib, sys
base=pathlib.Path.home()/"workspace/your_files/open-skills"
ok=True
for name in ["model-handoff","free-compute-hunter","aesthetic-gate"]:
    p=base/name/"SKILL.md"; t=p.read_text()
    checks=[bool(re.match(r"---\n(.*?)\n---",t,re.S)), f"name: {name}" in t, "description:" in t, "作者以及个人助手小光共同编写" in t]
    print(name, checks); ok=ok and all(checks)
print("ALL PASS" if ok else "FAIL"); sys.exit(0 if ok else 1)
