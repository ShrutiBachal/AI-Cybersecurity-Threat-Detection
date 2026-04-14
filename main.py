from src.data_preprocessing import load_data, clean_data, encode_features, scale_features
from src.train_model import train_rf
from src.anomaly_detection import train_isolation_forest
from src.evaluate import evaluate_model
from sklearn.model_selection import train_test_split
import numpy as np

# Step 1: Load Data
df = load_data("data/raw/nsl_kdd.csv")

# Step 2: Clean Data
df = clean_data(df)

# Step 3: Encode
df = encode_features(df)

# Step 4: Scale
X, y = scale_features(df)

# Step 5: Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

# Step 6: Train Models
rf_model = train_rf(X_train, y_train)
iso_model = train_isolation_forest(X_train)

# Step 7: Evaluate
evaluate_model(rf_model, X_test, y_test)