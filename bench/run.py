#!/usr/bin/env python3
"""Times each library writing the same six-column CSV to /dev/null. See bench/README.md."""
import os, subprocess, sys, tempfile
R, B = os.environ["RIVALS"], os.path.dirname(os.path.abspath(__file__))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1_000_000
MEASURE = os.path.join(tempfile.mkdtemp(), "measure")
subprocess.run(["cc", "-O2", "-static", "-o", MEASURE, f"{B}/measure.c"], check=True)
SPEC = "id:uuid,name,email,company,city,created:datetime"
fb = [os.environ.get("FAKE_BLOOD", "fake-blood"), "gen", SPEC, "-s", "1", "-n"]
jobs = [("fake-blood, 2 threads", fb, 5, {"BLOOD_THREADS": "2"}), ("fake-blood, 1 thread", fb, 5, {"BLOOD_THREADS": "1"}),
        ("fake-rs (Rust)", [f"{R}/rs/target/release/rs"], 5, {}), ("gofakeit (Go)", [f"{R}/go_bench"], 5, {}),
        ("faker-js (Node)", ["node", f"{B}/faker_js.mjs"], 3, {}), ("Mimesis (Python)", ["python3", f"{B}/mimesis_py.py"], 1, {}),
        ("Faker (Python)", ["python3", f"{B}/faker_py.py"], 1, {})]
print(f"{'':24}{'best s':>9}{'rows/s':>12}{'peak MB':>9}")
for name, cmd, runs, env in jobs:
    best, mem = 1e9, 0
    for _ in range(runs):
        out = subprocess.run([MEASURE] + cmd + [str(N)], env={**os.environ, **env}, check=True, capture_output=True, text=True).stdout.split()
        best, mem = min(best, float(out[0])), max(mem, int(out[1]) / 1024)
    print(f"{name:24}{best:9.3f}{N / best:12,.0f}{mem:9.1f}", flush=True)
