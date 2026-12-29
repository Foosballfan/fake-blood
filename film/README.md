# The announcement film

The film is written in Blood, on [Bloodshot](https://github.com/anomalyco/bloodshot) 0.1.1 and Blood 0.0.23.
Sources carry `.txt` so that `blood check` leaves them alone here.

| File | Goes in a Bloodshot checkout at |
|---|---|
| `fake_blood_film.blood.txt` | `src/examples/flagship/fake_blood_film.blood` |
| `shader_crime.blood.txt` | `src/shading/stamps/shader_crime.blood` |
| `voice/` | `assets/fakeblood/` |
| `registry.patch` | apply with `git apply` |

Install Noto Serif Display and JetBrains Mono at the paths near the end of the film, then run:

```sh
./scripts/bloodshot render fake_blood_film target/fake-blood-film.mp4 --no-verify
```

`--no-verify` is needed because the checker counts the film's off-frame cards and hard cuts as faults.

- The narrator is synthetic: Kokoro 1.0's `bm_george` voice (Apache-2.0), run with sherpa-onnx.
  Stress is marked by hand per line, then pitch and timing are adjusted with Praat.
- Olivia Powell is `fake-blood gen 'name,city,state,zip,blood_type,email' -n 1 -s 344`.
- The vials fill in real time from the one-thread results in `../bench/README.md`.
- The five tables on the board were filled with 20,000 rows each and loaded into Postgres 16.
