from sklearn.datasets import make_blobs
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

X, _ = make_blobs(n_samples=150, centers=3, cluster_std=0.7, random_state=42)
X_train, X_test = train_test_split(X, test_size=0.2, random_state=42)
scaler = MinMaxScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

model = KMeans(n_clusters=3, n_init=10, random_state=42)
model.fit(X_train_scaled)           # 정답 y를 전달하지 않음
cluster_pred = model.predict(X_test_scaled)
print('새 자료의 군집 번호:', cluster_pred)
print('훈련 관성:', model.inertia_)
print('테스트 실루엣:', silhouette_score(X_test_scaled, cluster_pred))
