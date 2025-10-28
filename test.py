import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

mlflow.set_tracking_uri(uri='http://localhost:5000')

mlflow.set_experiment("Iris_Experiment")


data = load_iris()
X_train, X_test, y_train, y_test = train_test_split(data.data, data.target, test_size=0.3, random_state=42)


with mlflow.start_run():

    clf = RandomForestClassifier(n_estimators=10)
    clf.fit(X_train, y_train)
    

    preds = clf.predict(X_test)
    acc = accuracy_score(y_test, preds)
    

    mlflow.log_param("n_estimators", 10)
    mlflow.log_metric("accuracy", acc)
    mlflow.sklearn.log_model(clf, "model")
    
    print(f"Model accuracy: {acc}")
