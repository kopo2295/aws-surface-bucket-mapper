from sklearn.ensemble import IsolationForest
import pandas as pd

def preprocess(df):
    #Example : encode categorial features, fill NAs, no0rmalize, etc.

    df = df.copy()
    #encode eventname as categorial codes
    df['eventName_enc'] = df['eventName'].astype('category').cat.codes

    #use encoded features for modeling
    features = df[['eventName_enc']]
    return features

def train_model(X):
    model = IsolationForest(contamination=0.01, random_state=42)
    model.fit(X)
    return model

def detect_anomalies(model, X):
    preds = model.predict(X)
    anomalies = preds == -1
    return anomalies
