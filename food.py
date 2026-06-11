import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score, classification_report

# Load multiple datasets
milk_data = pd.read_csv("milk_quality.csv")
food_data = pd.read_csv("food_adulteration.csv")

# Merge datasets (adjust columns as needed)
dataset = pd.concat([milk_data, food_data], ignore_index=True)

# Remove missing values
dataset = dataset.dropna()

# Features and target
X = dataset.drop("Adulterated", axis=1)
y = dataset["Adulterated"]

# Feature scaling
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42
)

# Random Forest Model
rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

print("Random Forest Accuracy:",
      accuracy_score(y_test, rf_predictions))

print(classification_report(y_test, rf_predictions))

# SVM Model
svm_model = SVC(kernel='rbf')

svm_model.fit(X_train, y_train)

svm_predictions = svm_model.predict(X_test)

print("SVM Accuracy:",
      accuracy_score(y_test, svm_predictions))