# fake-blood specification

Version 0.1.0. Targets Blood 0.0.26.

fake-blood generates realistic fake data: single values, tables, and whole relational databases.
It is a Blood library that needs no permissions, and a command-line program built on it.

## 1. What the existing libraries do, and what is taken from them

| Library | Taken | Left behind |
|---|---|---|
| Python Faker | Provider breadth, `.seed`, `.unique`, a CLI | `.unique` remembers every value and gives up after repeated collisions |
| faker-js | Modules by subject, weighted choice, a reference date for stable dates | Mutable global state |
| Ruby faker | Patterns such as `###-???` | Per-call locale lookup |
| gofakeit | Generating from a template, CSV, JSON and SQL output | Fields in a record that do not agree with each other |
| fake-rs | No runtime locale files | Needing a compile step to describe a record |
| Mimesis | Schema-first bulk generation | Buffering the whole result |

## 2. The one idea

Every cell is a pure function of `(seed, table, column name, row number)`. There is no stream of
random numbers that must be consumed in order. Five properties follow, and each has a test:

1. **Reproducible.** The same seed and arguments give the same bytes, on any number of threads.
2. **Seekable.** Rows 1,000,000 to 1,000,009 cost the same as rows 0 to 9 and match the full run.
3. **Stable columns.** Adding, removing or reordering a column leaves the other columns unchanged.
4. **Foreign keys without a lookup table.** A child recomputes its parent's key.
5. **Uniqueness without a set.** Unique integers come from a permutation of the range, and unique
   text carries its row number. Neither uses memory that grows with the row count.

## 3. Records agree with themselves

In one row, `name`, `first_name`, `last_name`, `gender`, `username` and `email` describe the same
person, and `city`, `state`, `state_code` and `zip` describe the same place.

## 4. Safe by default

- Email addresses use `example.com`, `example.org` and `example.net` (RFC 2606).
- US and UK phone numbers come from ranges reserved for fiction. Other locales use a plausible shape.
- US Social Security numbers start with 666, which is never issued.
- MAC addresses are locally administered.
- Card numbers pass the Luhn check, because form validators require it. They are random digits.
- Nothing here is suitable for secrets. The generator is not cryptographic.

## 5. Command line

```
fake-blood PROVIDER [-n N] [options]          one value per line
fake-blood gen 'COLUMN, COLUMN, ...' [options]   a table
fake-blood seed SCHEMA.sql [options]          fill every table in a CREATE TABLE script
fake-blood list                               every provider with an example
```

A column is `name:provider(arguments)?rate!`. `name:` may be left out. `?0.1` makes 10% of values
null. `!` makes values unique. The two marks can go in either order.

| Option | Meaning | Default |
|---|---|---|
| `-n`, `--rows N` | Rows (`seed`: rows per table) | 1 / 10 / 100 |
| `--rows TABLE=N` | Rows for one table, repeatable (`seed` only) | |
| `-s`, `--seed N` | Seed | random |
| `-l`, `--locale L` | `en_US en_GB de_DE fr_FR es_ES ja_JP` | `en_US` |
| `-f`, `--format F` | `csv tsv json jsonl sql` | `csv` |
| `-t`, `--table NAME` | Table name for SQL | `fake` |
| `-d`, `--dialect D` | `postgres mysql sqlite` | `postgres` |
| `--start N` | First row number | 0 |
| `--now DATE` | Date that relative dates count from | 2026-01-01 |

Errors go to stderr with exit status 2 and never leave partial output, except when writing fails.
A closed pipe (`| head`) ends the program quietly.

## 6. Seeding a database

`seed` reads `CREATE TABLE` statements and picks a provider for each column from, in order: its
foreign key, `CHECK (col IN (...))` or `ENUM`, its name, then its type. It then:

- writes parents before children, whatever order the file uses;
- honours `PRIMARY KEY`, `UNIQUE`, `NOT NULL`, `VARCHAR(n)`, `NUMERIC(p,s)` and simple numeric
  `CHECK` bounds;
- fills a join table whose key is two foreign keys with distinct pairs;
- points a self-reference at an earlier row, or null, or the row itself when null is not allowed;
- moves Postgres sequences past the ids it wrote;
- follows the `ALTER TABLE` statements `pg_dump` writes for keys, sequences and identities.

A cycle between tables is broken at a nullable column. If there is none, it is an error. Asking for more
unique rows than can exist is an error before anything is written.

Not in 0.1.0: other `ALTER TABLE` changes, composite foreign keys, arbitrary `CHECK` expressions, a
live database connection. The first three produce a warning that names the table.

## 7. Performance rules

- No heap allocation per value on the common path. Values are written straight into the output buffer.
- Memory is bounded by threads times chunk size, not by row count.
- Every published number names the machine, the versions and the command.
