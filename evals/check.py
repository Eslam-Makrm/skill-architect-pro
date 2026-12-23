from pathlib import Path
import sys, tempfile, zipfile, shutil
base=Path(__file__).resolve().parents[1]
source=base/'skills/skill-architect-pro'
sys.path.insert(0,str(source/'scripts'))
from package import package
with tempfile.TemporaryDirectory() as tmp:
    tmp=Path(tmp)
    root=tmp/source.name
    shutil.copytree(source,root)
    out=tmp/'ok.zip'
    package(root,out)
    with zipfile.ZipFile(out) as z:
        assert z.testzip() is None
        assert set(z.namelist())=={p.relative_to(tmp).as_posix() for p in root.rglob('*') if p.is_file()}
    print('PASS roundtrip and CRC')
    for name in ['.env','evals/a','x.pem','sub/key.key','x.zip','node_modules/a','link']:
        p=root/name
        p.parent.mkdir(exist_ok=True)
        if name=='link': p.symlink_to(root/'SKILL.md')
        else: p.touch()
        try: package(root,tmp/'bad.zip')
        except ValueError: print('PASS reject', name)
        else: raise AssertionError(name)
        p.unlink()
        if p.parent!=root: p.parent.rmdir()
    try: package(root,out)
    except FileExistsError: print('PASS no overwrite')
    else: raise AssertionError()
    (root/'SKILL.md').write_text('---\nname: wrong\n---')
    try: package(root,tmp/'wrong.zip')
    except ValueError: print('PASS invalid header')
    else: raise AssertionError()
import csv,re
main=(source/'SKILL.md').read_text()
assert (source/'LICENSE').read_bytes()==(base/'LICENSE').read_bytes()
for ref in re.findall(r'references/[a-z]+\.md',main):
    assert (source/ref).is_file()
rows=list(csv.DictReader((base/'requirements.tsv').open(),delimiter='\t'))
assert len(rows)==30 and all((source/r['location']).is_file() for r in rows)
for doc in base.glob('README*.md'):
    for link in re.findall(r'\]\(([^)]+)\)',doc.read_text()):
        if not link.startswith('https://'): assert (base/link).exists(),link
print('PASS license, references, requirements and local README links')
