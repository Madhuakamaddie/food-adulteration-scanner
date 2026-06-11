import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier

from xgboost import XGBClassifier

# Load Dataset
data = pd.read_csv("food_adulteration_dataset.csv")

# Features
X = data[['pH',
          'Temperature',
          'Conductivity',
          'Turbidity',
          'UV_Level',
          'Density']]

# Target
y = data['Adulterated']

# Train Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Scaling
scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# ------------------------
# Random Forest
# ------------------------
rf = RandomForestClassifier(
    n_estimators=200,
    max_depth=10,
    random_state=42
)

rf.fit(X_train, y_train)

rf_pred = rf.predict(X_test)

print("RF Accuracy:",
      accuracy_score(y_test, rf_pred))

# ------------------------
# SVM
# ------------------------
svm = SVC(
    kernel='rbf',
    C=10
)

svm.fit(X_train, y_train)

svm_pred = svm.predict(X_test)

print("SVM Accuracy:",
      accuracy_score(y_test, svm_pred))

# ------------------------
# XGBoost
# ------------------------
xgb = XGBClassifier(
    n_estimators=150,
    learning_rate=0.1,
    max_depth=5
)

xgb.fit(X_train, y_train)

xgb_pred = xgb.predict(X_test)

print("XGBoost Accuracy:",
      accuracy_score(y_test, xgb_pred))

# ------------------------
# Neural Network
# ------------------------
nn = MLPClassifier(
    hidden_layer_sizes=(128,64),
    max_iter=500
)

nn.fit(X_train, y_train)

nn_pred = nn.predict(X_test)

print("Neural Network Accuracy:",
      accuracy_score(y_test, nn_pred))