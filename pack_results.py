"""Collect what Claude needs into one small zip: results_for_claude.zip"""
import zipfile

import config as C

out = C.ROOT / "results_for_claude.zip"
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted((C.OUT / "tables").glob("*")) + sorted((C.OUT / "maps").glob("*.png")):
        z.write(p, p.relative_to(C.ROOT))
    log = C.OUT / "run_log.txt"
    if log.exists():
        z.write(log, log.relative_to(C.ROOT))
print(f"Written {out}  ({out.stat().st_size / 1e6:.1f} MB) - send this file to Claude.")
