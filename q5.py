
from sklearn.svm import SVC

model_linear = SVC(kernel='linear')
model_linear.fit(X_train, y_train)

model_rbf = SVC(kernel='rbf')
model_rbf.fit(X_train, y_train)
