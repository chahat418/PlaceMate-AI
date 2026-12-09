
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Create sample student dataset
data = {
    "cgpa": [8.5, 7.2, 9.1, 6.5, 8.0, 5.8, 7.8, 9.3,
             6.2, 8.7, 7.5, 5.5, 8.9, 6.8, 9.0, 7.1,
             8.2, 5.9, 7.9, 9.2, 6.4, 8.4, 7.3, 5.7,
             8.8, 6.9, 9.4, 7.6, 6.1, 8.1],
    "aptitude_score": [85, 70, 95, 60, 80, 50, 75, 96,
                       55, 90, 72, 45, 92, 65, 94, 68,
                       82, 52, 78, 97, 58, 86, 71, 48,
                       91, 66, 98, 74, 54, 83],
    "communication_score": [85, 75, 92, 60, 78, 50, 80, 95,
                            55, 88, 73, 45, 90, 65, 94, 70,
                            82, 52, 79, 96, 58, 86, 72, 48,
                            91, 67, 97, 76, 53, 84],
    "internship": ["Yes", "No", "Yes", "No", "Yes", "No",
                   "Yes", "Yes", "No", "Yes", "No", "No",
                   "Yes", "No", "Yes", "No", "Yes", "No",
                   "Yes", "Yes", "No", "Yes", "No", "No",
                   "Yes", "No", "Yes", "No", "No", "Yes"],
    "placement": [1, 0, 1, 0, 1, 0, 1, 1, 0, 1,
                  0, 0, 1, 0, 1, 0, 1, 0, 1, 1,
                  0, 1, 0, 0, 1, 0, 1, 0, 0, 1],
    "attendance": [92, 78, 95, 68, 88, 60, 82, 96, 65, 91,
                    75, 55, 94, 70, 93, 72, 86, 62, 84, 97,
                    67, 89, 77, 58, 92, 73, 98, 80, 64, 87]
}

df = pd.DataFrame(data)

# 2. Separate input features and target
X = df.drop("placement", axis=1)
y = df["placement"]

# 3. Preprocess numerical and categorical columns
numeric_features = [
    "cgpa",
    "attendance",
    "aptitude_score",
    "communication_score"
]
categorical_features = ["internship"]

preprocessor = ColumnTransformer([
    ("num", Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ]), numeric_features),

    ("cat", Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ]), categorical_features)
])

# 4. Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# 5. Train two models
models = {
    "Logistic Regression": LogisticRegression(),
    "Random Forest": RandomForestClassifier(
        n_estimators=100, random_state=42
    )
}

best_model = None
best_accuracy = -1
best_name = ""

for name, classifier in models.items():
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", classifier)
    ])

    pipeline.fit(X_train, y_train)
    predictions = pipeline.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    print(f"\n{name} Accuracy: {accuracy * 100:.2f}%")
    print(classification_report(y_test, predictions, zero_division=0))

    if accuracy > best_accuracy:
        best_accuracy = accuracy
        best_model = pipeline
        best_name = name

# 6. Save the best model
joblib.dump(best_model, "model.pkl")

print("\n------------------------------")
print("PLACEMATE AI MODEL TRAINED!")
print("Best Model:", best_name)
print(f"Test Accuracy: {best_accuracy * 100:.2f}%")
print("Model saved as model.pkl")
print("------------------------------")
