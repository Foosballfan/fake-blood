# Security

Only the latest version is supported.

Report a vulnerability privately through
[a security advisory](https://github.com/Foosballfan/fake-blood/security/advisories/new).
Do not open a public issue. Include the version, the command or code, and what can go wrong.

## What counts

- Memory safety faults.
- Unsafe escaping in SQL output.
- Generated contact data that could belong to a real person, where [SPEC.md](SPEC.md) says it can't.

## What does not

- Predictable output. fake-blood is not cryptographic.
- Card numbers and IBANs being random digits with valid checks. They are test data.
- Compiler bugs. Report those to [anomalyco/blood](https://github.com/anomalyco/blood).
