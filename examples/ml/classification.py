from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix

data = load_iris(as_frame=True)
X = data.data
y = data.target
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
scaler = MinMaxScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = KNeighborsClassifier(n_neighbors=5)
model.fit(X_train_scaled, y_train)
y_pred = model.predict(X_test_scaled)
print('정확도:', accuracy_score(y_test, y_pred))
print('정밀도:', precision_score(y_test, y_pred, average='macro', zero_division=0))
print('재현율:', recall_score(y_test, y_pred, average='macro', zero_division=0))
print('F1:', f1_score(y_test, y_pred, average='macro', zero_division=0))
print(confusion_matrix(y_test, y_pred, labels=[0, 1, 2]))
