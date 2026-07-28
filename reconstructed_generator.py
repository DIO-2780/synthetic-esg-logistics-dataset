"""Reconstructed synthetic-data generator for this portfolio repository.

The original code and seed were not retained. This file rebuilds the documented
field relationships, ranges, and deliberate raw-data issues; it is not a claim
of deterministic recovery of the historical Excel file.
"""

from __future__ import annotations

import csv
from datetime import date, timedelta
from pathlib import Path
from random import Random

HEADERS = [
    "date", "vehicle_type", "payload_tonnes", "distance_km", "diesel_l",
    "electricity_kwh", "region", "road_condition_level", "transport_cost_cny",
]
REGIONS = ["East", "North", "South", "Central", "Southwest", "Northeast"]


def one_decimal(rng: Random, low: float, high: float) -> float:
    return round(rng.uniform(low, high), 1)


def random_date(rng: Random) -> str:
    start = date(2024, 1, 1)
    return (start + timedelta(days=rng.randrange(366))).isoformat()


def make_record(rng: Random) -> dict[str, object]:
    vehicle = "Diesel" if rng.random() < 0.60 else "Electric"
    road = rng.choices([1, 2, 3, 4], weights=[20, 34, 27, 15], k=1)[0]
    if vehicle == "Diesel":
        payload = one_decimal(rng, 6.3, 19.5)
        distance = rng.randrange(230, 681, 10)
        diesel = round(distance * (0.20 + 0.004 * payload + 0.006 * (5 - road) + rng.uniform(-0.05, 0.05)), 1)
        electricity = None
        cost_rate = 3.8 + 0.22 * payload + 0.15 * (5 - road) + rng.uniform(-3.0, 3.0)
    else:
        payload = one_decimal(rng, 3.2, 9.7)
        distance = rng.randrange(100, 281, 10)
        diesel = None
        electricity = round(distance * (1.0 + 0.025 * payload + 0.04 * (5 - road) + rng.uniform(-0.22, 0.22)), 1)
        cost_rate = 4.4 + 0.22 * payload + 0.15 * (5 - road) + rng.uniform(-3.0, 3.0)
    return {
        "date": random_date(rng),
        "vehicle_type": vehicle,
        "payload_tonnes": payload,
        "distance_km": distance,
        "diesel_l": diesel,
        "electricity_kwh": electricity,
        "region": rng.choice(REGIONS),
        "road_condition_level": road,
        "transport_cost_cny": round(max(distance * cost_rate, 1), 2),
    }


def inject_learning_issues(records: list[dict[str, object]], rng: Random) -> list[dict[str, object]]:
    """Insert the four raw-data events shown in the cleaning workbook."""
    records.sort(key=lambda record: str(record["date"]))
    records[15]["payload_tonnes"] = -abs(float(records[15]["payload_tonnes"]))
    records[46]["region"] = "Eastt"
    records[70]["road_condition_level"] = "Good"
    duplicate = records[rng.randrange(len(records))].copy()
    duplicate["transport_cost_cny"] = round(float(duplicate["transport_cost_cny"]) + rng.uniform(-100, 100), 2)
    records.append(duplicate)
    return sorted(records, key=lambda record: str(record["date"]))


def clean_records(raw_records: list[dict[str, object]]) -> list[dict[str, object]]:
    cleaned: list[dict[str, object]] = []
    seen: set[tuple[object, ...]] = set()
    for record in raw_records:
        row = record.copy()
        row["payload_tonnes"] = abs(float(row["payload_tonnes"]))
        row["region"] = "East" if row["region"] == "Eastt" else row["region"]
        row["road_condition_level"] = 2 if row["road_condition_level"] == "Good" else row["road_condition_level"]
        key = tuple(row[field] for field in HEADERS if field != "transport_cost_cny")
        if key not in seen:
            cleaned.append(row)
            seen.add(key)
    return cleaned


def write_csv(path: Path, records: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS)
        writer.writeheader()
        writer.writerows(records)


def main(seed: int = 2024) -> None:
    rng = Random(seed)
    raw = inject_learning_issues([make_record(rng) for _ in range(96)], rng)
    clean = clean_records(raw)
    output = Path("generated")
    write_csv(output / "raw_dataset.csv", raw)
    write_csv(output / "clean_dataset.csv", clean)
    print(f"Wrote {len(raw)} raw records and {len(clean)} cleaned records to {output.resolve()}")


if __name__ == "__main__":
    main()
