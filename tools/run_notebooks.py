"""Run every project notebook top to bottom and save its outputs in place.

A notebook that fails is left unchanged, so a broken run never replaces good outputs.
Used by .github/workflows/notebooks.yml. Run it locally from the repo root: python tools/run_notebooks.py
"""
import glob, shutil, subprocess, sys, tempfile, time, os

failed = []
for nb in sorted(glob.glob("[0-9][0-9]-*/*.ipynb")):
    start = time.time()
    print(f"::group::Running {nb}", flush=True)
    with tempfile.TemporaryDirectory() as tmp:
        cmd = [sys.executable, "-m", "jupyter", "nbconvert", "--to", "notebook", "--execute",
               "--ExecutePreprocessor.timeout=3600",
               "--ExecutePreprocessor.kernel_name=python3",   # notebooks saved locally may name another kernel
               "--output-dir", tmp, nb]
        result = subprocess.run(cmd)
        executed = os.path.join(tmp, os.path.basename(nb))
        if result.returncode == 0 and os.path.exists(executed):
            shutil.copyfile(executed, nb)
            print(f"OK in {time.time() - start:.0f}s", flush=True)
        else:
            failed.append(nb)
            print(f"::warning file={nb}::Notebook failed; kept the previous version", flush=True)
    print("::endgroup::", flush=True)

print("Failed:" if failed else "All notebooks ran successfully.", *failed)
