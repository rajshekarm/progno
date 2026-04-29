import xgboost as xgb

class RiskModel:
    def __init__(self, model_path=None):
        self.model = xgb.XGBClassifier()
        if model_path:
            self.model.load_model(model_path)

    def predict(self, features):
        return self.model.predict_proba([features])[0][1]