"""Rebuild the standalone Lean 4 project in a fresh directory with cached libraries."""
from pathlib import Path
from time import monotonic
from datetime import datetime
import os, shutil, subprocess, sys, tempfile, re

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}

root = Path(__file__).resolve().parent
cache = Path(sys.argv[1]).resolve()
(root / ".lake").mkdir(exist_ok=True)
work = Path(tempfile.mkdtemp(dir=root / ".lake"))
os.environ.update(TMP=str(work), TEMP=str(work), LEAN_NUM_THREADS="2")

for src in [*root.glob("*.lean"), root / "lean-toolchain"]:
    shutil.copyfile(src, work / src.name)

cfg = (root / "lakefile.toml").read_text(encoding="utf-8").split("[[require]]")[0]
cfg += '[[lean_lib]]\nname = "Erdos317Part2"\n'
for name in "aesop batteries importGraph LeanSearchClient mathlib plausible proofwidgets Qq".split():
    path = cache / name / ".lake/build/lib/lean"
    assert path.is_dir(), f"missing cached library: {path}"
    pkg = "cached" + name
    (work / pkg).mkdir()
    (work / pkg / "lake-manifest.json").write_text(
        '{"version":"1.3.0","name":"' + pkg + '","packagesDir":".lake/packages","packages":[],"lakeDir":".lake"}',
        encoding="utf-8",
    )
    (work / pkg / "lakefile.toml").write_text(
        f"name = '{pkg}'\nleanLibDir = '{path.as_posix()}'\n",
        encoding="utf-8",
    )
    cfg += f"[[require]]\nname = '{pkg}'\npath = '{pkg}'\n"
(work / "lakefile.toml").write_text(cfg, encoding="utf-8")
print(work, flush=True)


def run(cmd: str) -> str:
    start = monotonic()
    print(datetime.now().isoformat(), cmd, flush=True)
    res = subprocess.run(cmd.split(), cwd=work, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    output = res.stdout.decode("utf-8")
    print(output, f"EXIT={res.returncode} seconds={monotonic()-start:.2f}", flush=True)
    res.check_returncode()
    return output


def check_axioms(output: str, full_name: str) -> None:
    m_none = re.search(rf"'{re.escape(full_name)}' does not depend on any axioms", output)
    if m_none:
        return
    m = re.search(rf"'{re.escape(full_name)}' depends on axioms: \[([^\]]*)\]", output)
    assert m, f"Missing axiom line for {full_name}"
    used = {x.strip() for x in m.group(1).split(",") if x.strip()}
    assert used <= ALLOWED_AXIOMS, f"Unexpected axioms for {full_name}: {used}"


try:
    run("lean --version")
    run("lake --no-cache --wfail build")
    run("lake env lean -E warning Erdos317Part2.lean")
    axioms_out = run("lake env lean -E warning Erdos317Part2AxiomCheck.lean")
    if "--update-axioms" in sys.argv:
        (root / "axioms.txt").write_text(axioms_out.replace("\r\n", "\n"), encoding="utf-8", newline="\n")
    elif (root / "axioms.txt").exists():
        assert axioms_out.splitlines() == (root / "axioms.txt").read_text(encoding="utf-8").splitlines()
    run("lake env leanchecker -v Erdos317Part2")
    out = axioms_out
    for mod in ["Bridge", "Erdos317TopBandLCM", "Erdos317HighestPowerDisjoint"]:
        if (work / f"{mod}.lean").exists():
            run(f"lake env lean -E warning -o .lake/build/lib/lean/{mod}.olean {mod}.lean")
            run(f"lake env leanchecker -v {mod}")
    if (work / "Audit.lean").exists():
        out += run("lake env lean -E warning Audit.lean")
    for src in sorted(work.glob("*.lean")):
        text = src.read_text(encoding="utf-8")
        assert src.read_bytes() == (root / src.name).read_bytes()
        code = re.sub(r"/-.*?-/", "", text, flags=re.S)
        code = re.sub(r"--[^\n]*", "", code)
        assert not re.search(r"\b(sorry|admit|axiom|native_decide|unsafe|implemented_by|sorryAx)\b", code), (
            f"Forbidden token in {src.name}"
        )
        for th in re.findall(r"^theorem (\w+)", code, re.M):
            check_axioms(out, "Erdos317Part2." + th)
        print(src.name, "checked, forbidden tokens in code = 0")
finally:
    shutil.rmtree(work, ignore_errors=True)
