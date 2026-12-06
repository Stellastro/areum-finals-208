from sklearn.datasets import load_iris
from sklearn.preprocessing import MinMaxScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

data = load_iris(as_frame=True)
X = data.data
scaler = MinMaxScaler()
X_scaled = scaler.fit_transform(X)
model = KMeans(n_clusters=3, random_state=42)
model.fit(X_scaled)
pred = model.predict(X_scaled)
centers = model.cluster_centers_
labels = model.labels_
print('군집 중심:', centers.round(3))
print('군집 번호:', pred)
print('실루엣:', silhouette_score(X_scaled, labels))
