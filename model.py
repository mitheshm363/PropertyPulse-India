<<<<<<< HEAD
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load cleaned data
df = pd.read_csv("cleaned_house_data.csv")

# Features used by ML model
features = [
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "sqft_lot",
    "floors",
    "waterfront",
    "view",
    "condition",
    "sqft_above",
    "sqft_basement",
    "yr_built",
    "yr_renovated"
]

X = df[features]
y = df["price"]

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Model
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=15,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(
    y_test,
    y_pred
)

r2 = r2_score(
    y_test,
    y_pred
)

print("================================")
print("GHAR MITRA AI MODEL")
print("================================")

print("MAE:", mae)
print("R2 Score:", r2)

# Save model
joblib.dump(
    model,
    "house_price_model.pkl"
)

=======
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load cleaned data
df = pd.read_csv("cleaned_house_data.csv")

# Features used by ML model
features = [
    "bedrooms",
    "bathrooms",
    "sqft_living",
    "sqft_lot",
    "floors",
    "waterfront",
    "view",
    "condition",
    "sqft_above",
    "sqft_basement",
    "yr_built",
    "yr_renovated"
]

X = df[features]
y = df["price"]

# Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42
)

# Model
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=15,
    random_state=42
)

# Train
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Evaluation
mae = mean_absolute_error(
    y_test,
    y_pred
)

r2 = r2_score(
    y_test,
    y_pred
)

print("================================")
print("GHAR MITRA AI MODEL")
print("================================")

print("MAE:", mae)
print("R2 Score:", r2)

# Save model
joblib.dump(
    model,
    "house_price_model.pkl"
)

>>>>>>> 8ae6221e7dc658838cad22330d642a0de2bdff87
print("\nModel saved successfully!")