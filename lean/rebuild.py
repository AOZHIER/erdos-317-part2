"""Rebuild the standalone project in a fresh directory with cached external libraries."""
from pathlib import Path
from time import monotonic
from datetime import datetime
import os, shutil, subprocess, sys, tempfile, re
root = Path(__file__).resolve().parent
cache = Path(sys.argv[1]).resolve()
(root/'.lake').mkdir(exist_ok=True)
work = Path(tempfile.mkdtemp(dir=root/'.lake'))
os.environ.update(TMP=str(work), TEMP=str(work), LEAN_NUM_THREADS='2')
for src in [*root.glob('*.lean'),root/'lean-toolchain']:
    shutil.copyfile(src,work/src.name)
cfg=(root/'lakefile.toml').read_text().split('[[require]]')[0]+'[[lean_lib]]\nname = "Erdos317Part2"\n'
for name in 'aesop batteries importGraph LeanSearchClient mathlib plausible proofwidgets Qq'.split():
    path = cache/name/'.lake/build/lib/lean'
    assert path.is_dir()
    pkg='cached'+name
    (work/pkg).mkdir()
    (work/pkg/'lake-manifest.json').write_text('{"version":"1.3.0","name":"'+pkg+'","packagesDir":".lake/packages","packages":[],"lakeDir":".lake"}')
    (work/pkg/'lakefile.toml').write_text(f"name = '{pkg}'\nleanLibDir = '{path}'\n")
    cfg+=f"[[require]]\nname = '{pkg}'\npath = '{pkg}'\n"
(work/'lakefile.toml').write_text(cfg)
print(work, flush=True)
def run(cmd):
    start=monotonic()
    print(datetime.now().isoformat(),cmd,flush=True)
    res=subprocess.run(cmd.split(),cwd=work,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    output=res.stdout.decode('utf-8')
    print(output, f'EXIT={res.returncode} seconds={monotonic()-start:.2f}',flush=True)
    res.check_returncode()
    return output
run("lean --version")
run("lake --no-cache --wfail build")
run("lake env lean -E warning Erdos317Part2.lean")
out=run("lake env lean -E warning Erdos317Part2AxiomCheck.lean")
assert out.splitlines()==(root/'axioms.txt').read_text().splitlines()
run("lake env leanchecker -v Erdos317Part2")
if (work/'Bridge.lean').exists():
    run("lake env lean -E warning -o .lake/build/lib/lean/Bridge.olean Bridge.lean")
    run("lake env leanchecker -v Bridge")
    out+=run("lake env lean -E warning Audit.lean")
for src in sorted(work.glob('*.lean')):
    text=src.read_text(encoding='utf8')
    assert src.read_bytes()==(root/src.name).read_bytes()
    code=re.sub(r'/-.*?-/|--[^\n]*','',text,flags=re.S)
    assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|sorryAx)\b',code)
    for th in re.findall(r'^theorem (\w+)',code,re.M):
        assert f"'{ 'Erdos317Part2.'+th }' depends on axioms: [propext, Classical.choice, Quot.sound]" in out
    print(src.name,'checked, forbidden tokens in code = 0')
