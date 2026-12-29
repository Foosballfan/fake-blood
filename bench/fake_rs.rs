use chrono::{DateTime, TimeZone, Utc};
use fake::Fake;
use fake::faker::{address::en::CityName, chrono::en::DateTimeBetween, company::en::CompanyName, internet::en::SafeEmail, name::en::Name};
use fake::uuid::UUIDv4;
use rand::{SeedableRng, rngs::SmallRng};
use std::io::{BufWriter, stdout};

fn main() {
    let n: u64 = std::env::args().nth(1).unwrap().parse().unwrap();
    let r = &mut SmallRng::seed_from_u64(1);
    let mut w = csv::Writer::from_writer(BufWriter::with_capacity(1 << 16, stdout().lock()));
    w.write_record(["id", "name", "email", "company", "city", "created"]).unwrap();
    let (a, b) = (Utc.with_ymd_and_hms(2024, 1, 1, 0, 0, 0).unwrap(), Utc.with_ymd_and_hms(2025, 12, 31, 0, 0, 0).unwrap());
    for _ in 0..n {
        let id: uuid::Uuid = UUIDv4.fake_with_rng(r);
        let name: String = Name().fake_with_rng(r);
        let email: String = SafeEmail().fake_with_rng(r);
        let company: String = CompanyName().fake_with_rng(r);
        let city: String = CityName().fake_with_rng(r);
        let at: DateTime<Utc> = DateTimeBetween(a, b).fake_with_rng(r);
        w.write_record([id.to_string(), name, email, company, city, at.format("%Y-%m-%d %H:%M:%S").to_string()]).unwrap();
    }
    w.flush().unwrap();
}
