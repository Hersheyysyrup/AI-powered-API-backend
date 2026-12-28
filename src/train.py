import joblib
import pandas as pd
from sklearn.ensemble import IsolationForest, RandomForestClassifier
from sklearn.metrics import classification_report
from sklearn.model_selection import cross_val_score, train_test_split
from xgboost import XGBClassifier

from app.features import prepare

df = pd.read_csv("data/ai4i2020.csv")
X= prepare(df)
y= df["Machine failure"]

X_train, X_test , y_train, y_test = train_test_split(
    X, y, test_size = 0.2, stratify = y, random_state = 42
)

ratio = (y_train ==0).sum() / (y_train == 1).sum()
models = {
    "random_forest": RandomForestClassifier(
        n_estimators= 300, class_weight = "balanced", random_state = 42

    ),
    "xgboost": XGBClassifier(
        n_estimators = 300, max_depth = 4, learning_Rate = 0.05,
        scale_pos_weight = ratio, random_state = 42
    ),
}

###pick the model using training data only
scores = {}
for name, model in models.items():
    scores[name] = cross_val_score(model, X_train, y_train, cv= 5, scoring = "f1").mean()
    print(name, "cross_validation F1:", round(scores[name], 3))

best_name = max(scores, key= scores.get)
best= models[best_name].fit(X_train, y_train)
print("\nBest:", best_name)
print(classification_report(y_test, best.predict(X_test), digits = 3))

iso = IsolationForest(contamination = 0.03, random_state=42)
iso.fit(X_train[y_train == 0])
flagged = iso.predict(X_test) == -1
print("Anomalies flagged:", flagged.sum())
print("Of those, real failures:", y_test[flagged].sum())

joblib.dump(best, "models/failure_model.joblib")
joblib.dump(iso, "models/anomaly_model.joblib")
print("Models saved")