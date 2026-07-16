import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# ==========================
# Load Dataset
# ==========================

df = pd.read_csv("Mall_Customers.csv")

print("Dataset Shape:", df.shape)
print(df.head())

# ==========================
# Remove CustomerID
# ==========================

df = df.drop("CustomerID", axis=1)

# ==========================
# Encode Gender
# ==========================

df["Gender"] = df["Gender"].map({
    "Male": 1,
    "Female": 0
})

# ==========================
# Features
# ==========================

X = df

# ==========================
# Feature Scaling
# ==========================

scaler = StandardScaler()

X_scaled = scaler.fit_transform(X)

# ==========================
# Elbow Method
# ==========================

wcss = []

for i in range(1, 11):
    kmeans = KMeans(
        n_clusters=i,
        init="k-means++",
        random_state=42,
        n_init=10
    )

    kmeans.fit(X_scaled)
    wcss.append(kmeans.inertia_)

# Plot Elbow Graph

plt.figure(figsize=(8,5))
plt.plot(range(1,11), wcss, marker="o")
plt.title("Elbow Method")
plt.xlabel("Number of Clusters")
plt.ylabel("WCSS")
plt.grid(True)
plt.savefig("output1.png")
plt.close()

# ==========================
# Train Final Model
# ==========================

kmeans = KMeans(
    n_clusters=5,
    init="k-means++",
    random_state=42,
    n_init=10
)

clusters = kmeans.fit_predict(X_scaled)

df["Cluster"] = clusters

# ==========================
# Scatter Plot
# ==========================

plt.figure(figsize=(8,6))

plt.scatter(
    df["Annual Income (k$)"],
    df["Spending Score (1-100)"],
    c=df["Cluster"]
)

plt.title("Customer Segments")
plt.xlabel("Annual Income (k$)")
plt.ylabel("Spending Score")
plt.savefig("output2.png")
plt.close()

# ==========================
# Save Files
# ==========================

joblib.dump(kmeans, "model.pkl")
joblib.dump(scaler, "scaler.pkl")

print("\nCluster Counts:")
print(df["Cluster"].value_counts())

print("\nFiles Generated Successfully!")
print("model.pkl")
print("scaler.pkl")
print("output1.png")
print("output2.png")