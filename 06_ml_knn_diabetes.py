#!/usr/bin/env python3
"""ML 2: K-Nearest Neighbors (KNN) Classification on diabetes.csv."""

import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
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


def main():
    csv_path = find_dataset("diabetes.csv")
    print(f"Loading dataset: {csv_path}")
    df = pd.read_csv(csv_path)
    print("Dataset shape:", df.shape)
    print(df.head())

    # Zero is not a valid reading in these columns
    for col in ["Glucose", "BloodPressure", "SkinThickness", "Insulin", "BMI"]:
        if col in df.columns:
            df[col] = df[col].replace(0, np.nan)
            df[col] = df[col].fillna(df[col].median())

    X = df.iloc[:, :-1]
    y = df.iloc[:, -1]  # last column = Outcome
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    sc = StandardScaler()
    X_train = sc.fit_transform(X_train)
    X_test = sc.transform(X_test)

    model = KNeighborsClassifier(n_neighbors=11)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)

    acc = accuracy_score(y_test, pred)
    print("\nConfusion matrix:\n", confusion_matrix(y_test, pred))
    print("Accuracy  :", acc)
    print("Error rate:", 1 - acc)
    print("Precision :", precision_score(y_test, pred, zero_division=0))
    print("Recall    :", recall_score(y_test, pred, zero_division=0))


if __name__ == "__main__":
    main()
