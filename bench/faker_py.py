import csv, sys
from faker import Faker
n = int(sys.argv[1]); Faker.seed(1); f = Faker("en_US")
w = csv.writer(sys.stdout, lineterminator="\n"); w.writerow(["id", "name", "email", "company", "city", "created"])
for _ in range(n):
    w.writerow([f.uuid4(), f.name(), f.email(), f.company(), f.city(), f.date_time_between("-2y").isoformat(" ")])
