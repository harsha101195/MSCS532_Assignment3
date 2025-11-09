import time
import random
import statistics
import json
import csv
import argparse
from quicksort import randomized_quicksort, deterministic_quicksort_first_pivot

def gen_sorted(n):
    return list(range(n))

def gen_reverse(n):
    return list(range(n, 0, -1))

def gen_random(n):
    return random.sample(range(10 * n), n)

def gen_repeated(n):
    return [random.randint(0, 9) for _ in range(n)]

def time_once(fn, arr):
    start = time.perf_counter()
    _ = fn(arr)
    return time.perf_counter() - start

def time_avg(fn, arr_gen, n, trials=5):
    times = []
    for _ in range(trials):
        arr = arr_gen(n)
        times.append(time_once(fn, arr))
    return statistics.mean(times), statistics.stdev(times) if len(times) > 1 else 0.0

def run_suite(sizes=(200, 800, 1600, 3200, 6400), trials=5):
    dists = [
        ("random", gen_random),
        ("sorted", gen_sorted),
        ("reverse", gen_reverse),
        ("repeated", gen_repeated),
    ]
    algs = [
        ("RandomizedQS", randomized_quicksort),
        ("DeterministicQS(first)", deterministic_quicksort_first_pivot),
    ]
    rows = []
    for n in sizes:
        for dist_name, dist_gen in dists:
            for alg_name, alg in algs:
                mean, sd = time_avg(alg, dist_gen, n, trials=trials)
                rows.append(
                    {
                        "n": n,
                        "distribution": dist_name,
                        "algorithm": alg_name,
                        "mean_seconds": mean,
                        "stdev_seconds": sd,
                    }
                )
    return rows

def main():
    parser = argparse.ArgumentParser(
        description="Benchmark Randomized vs Deterministic Quicksort"
    )
    parser.add_argument(
        "--sizes",
        type=int,
        nargs="+",
        default=[200, 800, 1600, 3200, 6400],
        help="Input sizes",
    )
    parser.add_argument(
        "--trials", type=int, default=5, help="Number of trials per configuration"
    )
    parser.add_argument(
        "--csv", default="results.csv", help="Output CSV file name (default: results.csv)"
    )
    parser.add_argument(
        "--json",
        default="results.json",
        help="Output JSON file name (default: results.json)",
    )
    args = parser.parse_args()

    print(f"Running benchmarks with sizes={args.sizes} and trials={args.trials}...")
    rows = run_suite(tuple(args.sizes), args.trials)

    with open(args.json, "w") as f:
        json.dump(rows, f, indent=2)

    with open(args.csv, "w", newline="") as f:
        writer = csv.DictWriter(
            f, fieldnames=["n", "distribution", "algorithm", "mean_seconds", "stdev_seconds"]
        )
        writer.writeheader()
        for r in rows:
            writer.writerow(r)

    print(f"Benchmark complete. Files written:\n - {args.csv}\n - {args.json}")

if __name__ == "__main__":
    main()