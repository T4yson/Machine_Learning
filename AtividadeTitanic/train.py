import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv('train.csv')

df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})
df['Age'] = df['Age'].fillna(df['Age'].median())

features = ['Pclass', 'Sex', 'Age', 'SibSp', 'Fare']
X = df[features]
y = df['Survived']


print("Treinando o modelo...")
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

joblib.dump(model, 'modelo.pkl')
print(" SUCESSO! Modelo treinado e salvo como 'modelo.pkl'!")