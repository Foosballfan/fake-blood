![Fake Blood: realistic fake data, written in Blood.](assets/banner.webp)

# fake-blood

[![BloodPkg](https://bloodpkg.org/badge/foosballfan/fake-blood.svg)](https://bloodpkg.org/pkg/foosballfan/fake-blood/)

Realistic fake data, fast. Written in [Blood](https://github.com/anomalyco/blood).

```console
$ fake-blood gen 'name, email, city, zip, blood_type' -n 3 -s 7
name,email,city,zip,blood_type
Aurora Munoz,amunoz@example.com,Jacksonville,32278,O-
Natalie Young,natalie.young69@example.net,Albuquerque,87136,O+
Zane Jones,zane.jones@example.org,Birmingham,35255,A+
```

- **Fast.** 2.8 million six-column rows a second on one thread: 4 times Rust's `fake`, 204 times Python's
  Faker. [How that was measured](bench/README.md).
- **Small.** An 854 KB program. A hundred million rows peak at 3.8 MB of memory.
- **Consistent.** In one row the email matches the name and the ZIP code matches the city.
- **Repeatable.** The same seed gives the same bytes on any number of threads.
- **Fills databases.** Give it a schema; it works out the foreign keys.

> Blood is pre-alpha and so is this. The output for a given seed may change before 1.0.

## Install

Download a program for Linux (x86-64 or arm64) or macOS 15 or later (Apple Silicon):

```sh
curl -fsSL https://github.com/Foosballfan/fake-blood/releases/latest/download/fake-blood-macos-arm64.tar.gz | tar -xz
./fake-blood-macos-arm64/fake-blood --version
```

For Linux, use `linux-x86_64` or `linux-arm64` instead of `macos-arm64`. It needs glibc (tested on Debian 12, not
Alpine) and an Intel Haswell, AMD Zen, AWS Graviton2 or Raspberry Pi 5 processor, or newer. Checksums are on the
[releases page](https://github.com/Foosballfan/fake-blood/releases).

Or build it yourself. That needs [Blood](https://blood-lang.org) 0.0.26 and Clang 16 or later.

```sh
git clone https://github.com/Foosballfan/fake-blood && cd fake-blood
blood build fake_blood_cli.main -o fake-blood
```

Run it as `./fake-blood`, or move it onto your `PATH` to use the commands below as written.

## Use

```sh
fake-blood email -n 5                       # one kind of value
fake-blood gen 'id:seq, name, email!' -n 100 -f json
fake-blood seed schema.sql -n 1000 | psql mydb
fake-blood list                             # all 79 providers, with examples
```

A column is `name:provider(arguments)?rate!`. Only the provider is required.

| Write | Get |
|---|---|
| `email` | a column called `email` |
| `contact:email` | the same, called `contact` |
| `age:int(18,90)` | arguments |
| `phone?0.2` | null 20% of the time |
| `email!` | no repeats |
| `plan:enum(free=8\|pro=2)` | weighted choices |
| `sku:pattern('AB-####-@@')` | `#` digits, `@` letters |

Formats are `csv`, `tsv`, `json`, `jsonl` and `sql`. Locales are `en_US`, `en_GB`, `de_DE`, `fr_FR`, `es_ES`
and `ja_JP`. `fake-blood --help` has the rest.

## Fill a database

`seed` reads `CREATE TABLE` statements, or the output of `pg_dump --schema-only`:

```sh
pg_dump --schema-only shop > schema.sql
fake-blood seed schema.sql -n 10000 --rows order_items=50000 -s 1 | psql shop_test
```

It writes parents first and respects primary keys, unique columns, join tables, self-references,
enums, lengths, precision and simple `CHECK`s. It then moves Postgres sequences on, so your next
insert works. Anything it can't follow becomes a warning that names the table.

Generated schemas have been loaded into Postgres 16 with every constraint on. SQLite has been
tested with a single table. MySQL output is written to its rules but hasn't been run against a server.

## Use it from Blood

```blood
let f = fake_blood.Faker.new(42)
f.name()                    // "Isaiah Thomas"
let who = f.person()        // name, username and email that agree
f.value("int(1,6)")?        // anything the command line takes
```

The library asks for no permissions: it can't touch files, the network, the clock or threads.
[examples/library](examples/library/main.blood) runs with `blood run library_example.main`.

## How it works

There is no stream of random numbers. Each cell is a pure function of the seed, the table, the column
and the row. Threads need no coordination, any row can be made alone, and a foreign key is found by
recomputing the parent's key instead of remembering it. [SPEC.md](SPEC.md) has the details.

## Good to know

- Email addresses, US and UK phone numbers and US Social Security numbers come from ranges that
  can't belong to anyone. Card numbers and IBANs are random digits with valid checks, so treat them
  as test data only.
- It is not cryptographic. Don't use it for passwords or tokens you rely on.
- Not affiliated with Anomaly or any of the Faker projects.

## Test

```sh
blood check && blood test
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Report vulnerabilities as described in [SECURITY.md](SECURITY.md).

[MIT](LICENSE).
