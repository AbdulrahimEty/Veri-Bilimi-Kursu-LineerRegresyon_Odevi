import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from fontTools.misc.symfont import printGreenPen

# Atıl Samancıoğlu Udemy veri bilimi kursu bölüm 38 lineer regresyon ödevine ithafen yapılmıştır.

df = pd.read_csv('data/CarPrice_Assignment.csv')

#print(df.head())

#print(df.info())

df['marka'] = df['CarName'].apply(lambda x: x.split(' ')[0].lower())

df.drop('CarName', axis=1, inplace=True)

# car ıd kolonu gereksiz diye siliyorum
df.drop('car_ID', axis=1, inplace=True)

# kolonlara muhmetelen encoding yapacağım ondan ayırdım
numeric_columns = []
categorical_columns = []

for col in df:
    if df[col].dtype in ['int64', 'float64']:
        numeric_columns.append(col)
    else:
        categorical_columns.append(col)


#print(numeric_columns)
#print(categorical_columns)

brand_counts = df['marka'].value_counts()

nadir_markalar = brand_counts[brand_counts < 5].index

df['marka'] = df['marka'].replace(nadir_markalar, 'other')

df_encoded = pd.get_dummies(df, columns=categorical_columns, drop_first=True)

#print(df_encoded.head())
#print(df_encoded.columns)

X = df_encoded.drop('price', axis=1)
y = df_encoded['price']

from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)

if 'price' in numeric_columns:
    numeric_columns.remove('price')


from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

regressor = LinearRegression()
regressor.fit(X_train, y_train)
y_pred = regressor.predict(X_test)


print("mse: ", mean_squared_error(y_test, y_pred))
print("r2 scoru: " ,r2_score(y_test, y_pred))
print("mae: " ,mean_absolute_error(y_test, y_pred))





