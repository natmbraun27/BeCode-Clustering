import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, classification_report
from sklearn.cluster import KMeans
import hdbscan

df = pd.read_csv('data.csv')
scaler = StandardScaler()
scaled_data = scaler.fit_transform(df)
pca = PCA(n_components=3)
reduced_data = pca.fit_transform(scaled_data)

kmeans_kwargs = {
"init": "random",
"n_init": 10,
"random_state": 1,
}
sse = []
for k in range(1, 11):
    kmeans = KMeans(n_clusters=k, **kmeans_kwargs)
    kmeans.fit(scaled_data)
    sse.append(kmeans.inertia_)
plt.plot(range(1, 11), sse)
plt.xticks(range(1, 11))
plt.xlabel("Number of Clusters")
plt.ylabel("SSE")
plt.show()

kmeans = KMeans(init="random", n_clusters=1, n_init=10, random_state=1)
kmeans.fit(reduced_data)

plt.scatter(reduced_data[:,0], reduced_data[:,1], c=kmeans.labels_)
plt.title('Combined - mean + std')
plt.show()
kmeans.labels_
