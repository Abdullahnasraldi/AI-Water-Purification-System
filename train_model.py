# train_model.py
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

df = pd.read_csv('dataset.csv')
X = df[['TDS','pH','volume_liters']]
y = df[['mac_grams','chemical_grams']]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)
print('Train score:', model.score(X_train, y_train))
print('Test score:', model.score(X_test, y_test))
joblib.dump(model, 'dosage_model.joblib')
print('Saved model to dosage_model.joblib')
