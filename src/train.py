import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
from sklearn.preprocessing import LabelEncoder
import mlflow
import mlflow.sklearn
import joblib

# 1. Charger les données
df = pd.read_csv("data/Crop_recommendation.csv", sep=";")

X = df.drop(columns=["label"])
y = df["label"]

# 2. Encoder le label (texte -> entier), on sauvegarde l'encodeur pour l'API plus tard
le = LabelEncoder()
y_encoded = le.fit_transform(y)
joblib.dump(le, "models/label_encoder.pkl")

# 3. Split train/test
X_train, X_test, y_train, y_test = train_test_split(
    X, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
)

# 4. Tracking MLflow
mlflow.set_experiment("crop-recommendation")

with mlflow.start_run():
    n_estimators = 200
    max_depth = 10

    model = RandomForestClassifier(
        n_estimators=n_estimators,
        max_depth=max_depth,
        random_state=42
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    # Log des hyperparamètres et métriques
    mlflow.log_param("n_estimators", n_estimators)
    mlflow.log_param("max_depth", max_depth)
    mlflow.log_metric("accuracy", acc)

    # Log du modèle dans MLflow
    mlflow.sklearn.log_model(model, "model", serialization_format="pickle")

    print(f"Accuracy: {acc:.4f}")
    print(classification_report(y_test, y_pred, target_names=le.classes_))

# 5. Sauvegarde du modèle pour l'API (hors MLflow, fichier direct utilisé par FastAPI)
joblib.dump(model, "models/model.pkl")