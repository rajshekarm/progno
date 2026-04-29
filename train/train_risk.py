import xgboost as xgb
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_classification

X, y = make_classification(n_samples=1000, n_features=10)

X_train, X_test, y_train, y_test = train_test_split(X, y)

model = xgb.XGBClassifier()
model.fit(X_train, y_train)

model.save_model("risk_model.json")