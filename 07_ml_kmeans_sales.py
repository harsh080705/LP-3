#!/usr/bin/env python3
"""ML 3: K-Means Clustering on sales_data_sample.csv using Elbow Method."""

import os
import sys
from pathlib import Path

import matplotlib


def has_display():
    if sys.platform == "win32":
        return True
    return bool(os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY"))


if not has_display():
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler


def find_dataset(filename):
    if len(sys.argv) > 1 and os.path.isfile(sys.argv[1]):
        return sys.argv[1]

    search_dirs = [
        Path.cwd(),
        Path(__file__).resolve().parent,
        Path.home(),
        Path.home() / "Desktop",
        Path.home() / "Downloads",
        Path.home() / "Documents",
        Path.home() / "datasets",
        Path.home() / "Datasets",
    ]
    target_lower = filename.lower()
    for folder in search_dirs:
        try:
            if not folder.is_dir():
                continue
            exact = folder / filename
            if exact.is_file():
                return str(exact)
            for entry in folder.iterdir():
                if entry.is_file() and entry.name.lower() == target_lower:
                    return str(entry)
        except OSError:
            continue

    entered = input(f"{filename} not found automatically. Enter full path to {filename}: ").strip()
    if os.path.isfile(entered):
        return entered
    print(f"Error: file not found: {entered}")
    sys.exit(1)


def show_or_save(filename):
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    print(f"Saved plot: {filename}")
    if has_display() and matplotlib.get_backend().lower() != "agg":
        plt.show()
    plt.close()


def main():
    csv_path = find_dataset("sales_data_sample.csv")
    print(f"Loading dataset: {csv_path}")
    df = pd.read_csv(csv_path, encoding="latin1")
    print("Dataset shape:", df.shape)
    print(df[["QUANTITYORDERED", "PRICEEACH", "SALES", "MSRP"]].head())

    data = df[["QUANTITYORDERED", "PRICEEACH", "SALES", "MSRP"]].dropna()
    X = StandardScaler().fit_transform(data)

    # Elbow method
    max_k = min(10, len(data))
    wcss = []
    print("\nWCSS values for Elbow Method:")
    for k_val in range(1, max_k + 1):
        km = KMeans(n_clusters=k_val, n_init=10, random_state=42)
        km.fit(X)
        wcss.append(km.inertia_)
        print(f"  K={k_val:2d} -> WCSS={km.inertia_:.2f}")

    plt.figure(figsize=(8, 4))
    plt.plot(range(1, max_k + 1), wcss, marker="o")
    plt.xlabel("K")
    plt.ylabel("WCSS")
    plt.title("Elbow Method")
    show_or_save("sales_elbow.png")

    k = int(input("K at the elbow: "))
    if not (1 <= k <= len(data)):
        print(f"Error: K must be between 1 and {len(data)}.")
        sys.exit(1)

    km = KMeans(n_clusters=k, n_init=10, random_state=42)
    labels = km.fit_predict(X)

    plt.figure(figsize=(8, 5))
    plt.scatter(data["QUANTITYORDERED"], data["SALES"], c=labels, cmap="viridis")
    plt.xlabel("Quantity ordered")
    plt.ylabel("Sales")
    plt.title(f"K-Means Clusters (K={k})")
    show_or_save("sales_clusters.png")

    print("\nCluster-wise feature means:")
    print(data.assign(cluster=labels).groupby("cluster").mean())


if __name__ == "__main__":
    main()
