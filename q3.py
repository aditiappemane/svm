
X = df[['Age', 'EstimatedSalary']]
y = df['Purchased']

from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
