import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import pickle

df = pd.read_csv("../data/data.csv")
df['datetime'] = pd.to_datetime(df['datetime'])
df['hour'] = df['datetime'].dt.hour

X = df[['hour']]
y = df['rides']

model = RandomForestRegressor()
model.fit(X, y)

with open("model.pkl","wb") as f:
    pickle.dump(model,f)

print("Advanced model trained!")
