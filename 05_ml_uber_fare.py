#!/usr/bin/env python3
"""ML 1: Uber Fare Prediction (Linear Regression & Random Forest)."""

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
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

try:
    import seaborn as sns
except ImportError:
    sns = None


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
    csv_path = find_dataset("uber.csv")
    print(f"Loading dataset: {csv_path}")
    df = pd.read_csv(csv_path)
    print("Dataset shape:", df.shape)
    print(df.head())

    # 1. Pre-processing
    df = df.drop(columns=["Unnamed: 0", "key"], errors="ignore").dropna()
    dt = pd.to_datetime(df["pickup_datetime"], utc=True, errors="coerce")
    df = df[dt.notna()].copy()
    dt = dt[dt.notna()]
    df["hour"], df["day"] = dt.dt.hour, dt.dt.day_of_week
    df["month"], df["year"] = dt.dt.month, dt.dt.year
    df = df.drop(columns=["pickup_datetime"])

    # Remove impossible coordinates
    for col in ["pickup_latitude", "dropoff_latitude"]:
        df = df[df[col].between(-90, 90)]
    for col in ["pickup_longitude", "dropoff_longitude"]:
        df = df[df[col].between(-180, 180)]

    # Distance in km (Haversine formula)
    lat1, lon1, lat2, lon2 = map(
        np.radians,
        [df.pickup_latitude, df.pickup_longitude, df.dropoff_latitude, df.dropoff_longitude],
    )
    a = (
        np.sin((lat2 - lat1) / 2) ** 2
        + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    )
    df["distance"] = 2 * 6371 * np.arcsin(np.sqrt(np.clip(a, 0.0, 1.0)))

    # 2. Outliers (IQR method)
    plt.figure(figsize=(8, 4))
    if sns is not None:
        sns.boxplot(x=df["fare_amount"])
    else:
        plt.boxplot(df["fare_amount"], vert=False)
    plt.title("Fare Amount Boxplot (Before Outlier Removal)")
    show_or_save("uber_boxplot.png")

    for col in ["fare_amount", "distance"]:
        q1, q3 = df[col].quantile([0.25, 0.75])
        iqr = q3 - q1
        df = df[df[col].between(q1 - 1.5 * iqr, q3 + 1.5 * iqr)]
    df = df[(df.fare_amount > 0) & (df.distance > 0)]
    print("Rows after outlier removal:", len(df))

    # 3. Correlation
    corr = df.select_dtypes(include=[np.number]).corr()
    plt.figure(figsize=(10, 7))
    if sns is not None:
        sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm")
    else:
        plt.imshow(corr, cmap="coolwarm")
        plt.colorbar()
        plt.xticks(range(len(corr.columns)), corr.columns, rotation=45, ha="right")
        plt.yticks(range(len(corr.columns)), corr.columns)
    plt.title("Feature Correlation Matrix")
    show_or_save("uber_correlation.png")

    # 4. Models
    numeric_df = df.select_dtypes(include=[np.number])
    X = numeric_df.drop(columns=["fare_amount"])
    y = numeric_df["fare_amount"]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    models = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=50, random_state=42, n_jobs=-1),
    }
    for name, model in models.items():
        print(f"\nTraining {name}...")
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        print(name)
        print("  R2  :", r2_score(y_test, pred))
        print("  RMSE:", np.sqrt(mean_squared_error(y_test, pred)))
        print("  MAE :", mean_absolute_error(y_test, pred))


if __name__ == "__main__":
    main()
