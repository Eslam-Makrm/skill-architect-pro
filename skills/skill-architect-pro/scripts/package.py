"""Local packaging for the architect's restricted two-field format. Python 3.9+."""
from pathlib import Path
import json, re, sys, zipfile

def package(root, output):
    root, output = Path(root), Path(output)
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Expected a real skill directory")
    root = root.resolve()
    if root in output.resolve().parents:
        raise ValueError("Write outside source")
    if len(root.name)>64 or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", root.name):
        raise ValueError("Invalid directory name")
    files = []
    for p in sorted(root.rglob("*")):
        rel = p.relative_to(root)
        if p.is_symlink() or any(x.startswith(".") or x in {"evals","node_modules","__pycache__"} or ":" in x or "\\" in x for x in rel.parts):
            raise ValueError(f"Review excluded path {rel}")
        if p.is_dir():
            continue
        if not p.is_file() or p.suffix.lower() in {".key",".pem",".pyc",".zip"}:
            raise ValueError(f"Review file {rel}")
        files.append(p)
    lines = (root/"SKILL.md").read_text(encoding="utf8").splitlines()
    if lines[:2]!=["---","name: "+root.name] or lines[3:4]!=["---"] or not lines[2].startswith('description: "') or not "".join(lines[4:]).strip():
        raise ValueError("Expected two-field header and instructions")
    desc = json.loads(lines[2][13:])
    if not desc.strip() or len(desc)>1024 or any(x in desc for x in "<>"):
        raise ValueError("Check description")
    with zipfile.ZipFile(output,"x",zipfile.ZIP_DEFLATED) as z:
        for p in files:
            name = p.relative_to(root.parent).as_posix()
            print(name)
            z.write(p,name)

if __name__=="__main__":
    package(*sys.argv[1:])
