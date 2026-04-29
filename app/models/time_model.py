import xgboost as xgb

class TimeModel:
    def __init__(self, model_path=None):
        self.model = xgb.XGBRegressor()
        if model_path:
            self.model.load_model(model_path)

    def predict(self, features):
        return float(self.model.predict([features])[0])