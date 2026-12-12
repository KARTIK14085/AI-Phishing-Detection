from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import pandas as pd
import joblib
from feature import extract_feature

data =pd.read_csv("phishing_site_urls.csv")

data = data.fillna("NAN")
data=data.drop_duplicates()

X=[]
for url in  data["URL"]:
    features = extract_feature(url)
    X.append(features)

y=data["Label"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model=RandomForestClassifier(n_estimators=100)
model.fit(X_train,y_train)
prediction=model.predict(X_test)

accuracy=accuracy_score(y_test,prediction)
print("Model Accuracy:", accuracy * 100)

joblib.dump(model, "phishing_model.pkl")