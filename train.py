"""Download the data, train a Random Forest, print the results, save the model."""
import os

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (accuracy_score, classification_report,
                             confusion_matrix)
from sklearn.model_selection import GroupShuffleSplit

from features import clean_url, extract_features, get_host

DATA_URL = ("https://raw.githubusercontent.com/incertum/cyber-matrix-ai/master/"
            "Malicious-URL-Detection-Deep-Learning/data/url_data_mega_deep_learning.csv")
DATA_FILE = "urls.csv"


def main():
    # 1. Load (download only the first time)
    if not os.path.exists(DATA_FILE):
        pd.read_csv(DATA_URL).to_csv(DATA_FILE, index=False)
    df = pd.read_csv(DATA_FILE).dropna()

    # 2. Remove duplicate URLs
    df["url"] = df["url"].map(clean_url)
    df = df[df.groupby("url")["isMalicious"].transform("nunique") == 1]  # conflicting labels
    df = df.drop_duplicates(subset="url")

    # 3. Features (X) and labels (y): 0 = legitimate, 1 = malicious (includes phishing)
    X = pd.DataFrame([extract_features(u) for u in df["url"]])
    y = df["isMalicious"].to_numpy()

    # 4. 80/20 split by domain: a website is never in both train and test
    hosts = df["url"].map(get_host)
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    train_i, test_i = next(splitter.split(X, y, groups=hosts))

    # The data has very few homepages, so add the homepage (domain only) of each
    # legitimate URL. Only training domains are used, so the test set stays unseen.
    train_urls = df.iloc[train_i]
    homes = train_urls[train_urls["isMalicious"] == 0]["url"].map(get_host)
    X_home = pd.DataFrame([extract_features(h) for h in homes.unique() if h])
    X_train = pd.concat([X.iloc[train_i], X_home])
    y_train = [*y[train_i], *[0] * len(X_home)]
    print(f"Homepages added to training: {len(X_home)}")

    # 5. Train
    model = RandomForestClassifier(n_estimators=100, max_depth=18,
                                   min_samples_leaf=5, random_state=42, n_jobs=-1)
    model.fit(X_train, y_train)

    # 6. Evaluate on URLs the model has never seen
    pred = model.predict(X.iloc[test_i])
    print(f"Rows: train={len(train_i)}, test={len(test_i)}")
    print(f"Accuracy: {accuracy_score(y[test_i], pred):.4f}\n")
    print(classification_report(y[test_i], pred, digits=4,
                                target_names=["Legitimate", "Malicious"]))
    print("Confusion matrix [rows = actual, columns = predicted]")
    print(confusion_matrix(y[test_i], pred))
    print("\nFeature importance")
    print(pd.Series(model.feature_importances_, index=X.columns)
          .sort_values(ascending=False).round(3))

    joblib.dump(model, "model.joblib", compress=3)


if __name__ == "__main__":
    main()