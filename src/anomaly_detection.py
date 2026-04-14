from sklearn.ensemble import IsolationForest
import pickle

def train_isolation_forest(X_train):
    iso = IsolationForest(contamination=0.1)
    iso.fit(X_train)

    with open("models/isolation_forest.pkl", "wb") as f:
        pickle.dump(iso, f)

    print("Isolation Forest model trained successfully!")

    return iso