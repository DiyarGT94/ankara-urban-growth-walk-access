"""Run the whole pipeline in order:  python run_all.py   (or  python run_all.py 5  to start at step 5).

Everything printed is also written to outputs/run_log.txt.
"""
import sys
import time
import traceback

import config as C


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, s):
        for st in self.streams:
            st.write(s); st.flush()

    def flush(self):
        for st in self.streams:
            st.flush()


if __name__ == "__main__":
    start = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    log = open(C.OUT / "run_log.txt", "a", encoding="utf-8")
    sys.stdout = sys.stderr = Tee(sys.__stdout__, log)
    print(f"\n##### run started {time.strftime('%Y-%m-%d %H:%M')} from step {start}")
    import s01_boundaries, s02_landsat, s03_classify, s04_change, \
        s05_osm, s06_walk_access, s07_overlay_stats, s08_maps
    steps = [s01_boundaries, s02_landsat, s03_classify, s04_change,
             s05_osm, s06_walk_access, s07_overlay_stats, s08_maps]
    for i, step in enumerate(steps, start=1):
        if i < start:
            continue
        t0 = time.time()
        print(f"\n=== Step {i}: {step.__doc__.splitlines()[0]}")
        try:
            step.main()
        except Exception:
            traceback.print_exc()
            print(f"\n!!! Step {i} failed. Fix the error, then run:  python run_all.py {i}")
            sys.exit(1)
        print(f"=== Step {i} finished in {(time.time() - t0) / 60:.1f} min")
    print("\nAll steps done. Now run:  python pack_results.py")
