# Benchmark

One job for every library: a million rows of `id, name, email, company, city, created` as CSV to
`/dev/null`.

| | Best time | Rows a second | Peak memory |
|---|---:|---:|---:|
| **fake-blood, 2 threads** | 0.21 s | 4,856,000 | 3.7 MB |
| **fake-blood, 1 thread** | 0.36 s | 2,782,000 | 2.7 MB |
| [fake](https://github.com/cksac/fake-rs) 5.1.0 (Rust) | 1.44 s | 697,000 | 2.2 MB |
| [gofakeit](https://github.com/brianvoe/gofakeit) 7.20.6 (Go) | 1.61 s | 621,000 | 12.0 MB |
| [Mimesis](https://github.com/lk-geimfari/mimesis) 23.0.0 (Python) | 20.4 s | 49,000 | 26.0 MB |
| [faker-js](https://github.com/faker-js/faker) 10.6.0 (Node) | 22.9 s | 43,600 | 91.3 MB |
| [Faker](https://github.com/joke2k/faker) 40.83.0 (Python) | 73.3 s | 13,600 | 25.4 MB |

Measured on 28 December 2026 on a 2-vCPU cloud machine (Intel Xeon, 2.6 GHz, Linux), with Blood 0.0.26,
Rust 1.100.1, Go 1.27.5, Node 22.24.0 and Python 3.13.18. Best of five runs for the compiled programs,
three for Node and one for Python.

## How to read it

- The values are not identical. fake-blood draws from smaller word lists than the older libraries
  and offers fewer locales.
- The other libraries hand back a new string for each value. fake-blood writes straight into its
  output buffer, which is much of the difference. Its own `Faker` API returns strings too, and is slower.
- The Rust library uses the least memory.
- Starting Python or Node takes under a second of their times.

## Run it

`run.py` expects each rival built under `$RIVALS`: `rs/target/release/rs` from `fake_rs.rs`,
`go_bench` from `gofakeit.go`, and `@faker-js/faker` in `node_modules`.

```sh
RIVALS=~/rivals FAKE_BLOOD=./fake-blood python3 run.py
```

`measure.c` launches each program. Linux counts a launcher's own memory in its child's peak, so
timing from Python alone would report about 14 MB for every small program.
