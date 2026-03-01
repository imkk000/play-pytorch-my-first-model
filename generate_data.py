import csv
import random


def generate_additional(n: int) -> list[tuple]:
    data = []
    for _ in range(n):
        a = random.randint(0, 100)
        b = random.randint(0, 100)
        data.append((a, b, a + b))
    return data


def write_to_csv(data: list[tuple], path: str):
    with open(path, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["a", "b", "result"])
        for row in data:
            writer.writerow([row[0], row[1], row[2]])


data = generate_additional(1000)
write_to_csv(data, "dataset.csv")
