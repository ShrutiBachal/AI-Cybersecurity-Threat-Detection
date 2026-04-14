from sklearn.ensemble import RandomForestClassifier
import pickle

def train_rf(X_train, y_train):
    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)

    # Save model
    with open("models/random_forest.pkl", "wb") as f:
        pickle.dump(model, f)

    print("Random Forest model trained successfully!")

    return model