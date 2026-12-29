# Contributing

## Set up

Install [Blood](https://blood-lang.org) 0.0.26 and Clang 16 or later.

```sh
blood check && blood test
blood build fake_blood_cli.main -o fake-blood
```

## Propose a change

Open an issue first for anything large. Then fork, make a branch and open a pull request.
Add a test for new behaviour, and update [SPEC.md](SPEC.md) and [README.md](README.md) if behaviour changes.
Say if the output for an existing seed changes.

Never put real personal data in code, tests, issues or pull requests.

## Design rules

[SPEC.md](SPEC.md) is the reference. A change must keep these:

- Each cell is a pure function of the seed, table, column name and row number.
- The library asks for no capabilities.
- Contact data comes from safe ranges where SPEC.md says so.
- No heap allocation per value on the common path.

## Merging

Changes go in through a pull request. CI must pass and the maintainer must review it.
CI for an outside contributor runs only after the maintainer approves it.

Contributions are under the [MIT license](LICENSE).
