import csv, sys
from mimesis import Generic, Locale
n = int(sys.argv[1]); g = Generic(Locale.EN, seed=1)
w = csv.writer(sys.stdout, lineterminator="\n"); w.writerow(["id", "name", "email", "company", "city", "created"])
for _ in range(n):
    w.writerow([g.cryptographic.uuid(), g.person.full_name(), g.person.email(), g.finance.company(), g.address.city(), g.datetime.datetime(start=2024, end=2025).isoformat(" ")])
