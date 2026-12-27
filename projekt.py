import pandas as pd
import matplotlib.pyplot as plt
import time
import sys

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
from sklearn.cluster import Birch
from clarans import FastCLARANS
from sklearn.metrics import silhouette_score
from sklearn.metrics import davies_bouldin_score
from pathlib import Path

# custom CLARA
import clara as cl

if(len(sys.argv) < 2):
    print("No file provided")
    exit(-1)

filepath = Path(sys.argv[1])

if(filepath.exists() == False):
    print("No such file")
    exit(-1)

df = pd.read_csv(sys.argv[1], sep=";")

SilhouetteFlag = False
ClaransFlag = True
AvgFeatureFlag = False

if(len(sys.argv) > 2):
    ClaransFlag =  not "-c" in sys.argv
    AvgFeatureFlag = "-a" in sys.argv
    SilhouetteFlag = "-s" in sys.argv
    
name = sys.argv[1].split("/").pop().split(".")[0]


features = []

if(AvgFeatureFlag):
    features = [c for c in df.columns if c.endswith("_avg")]
else:
    features = [
        "power_58_avg",
        "power_62_avg",
        "wind_speed_59_avg",
        "wind_speed_60_avg",
        "wind_speed_61_avg",
        "reactive_power_11_avg"
    ]

X = df[features]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

pca = PCA(n_components=2)

X_pca = pca.fit_transform(X_scaled)


# how long
timeArr = []

# K-means

start = time.time()

kmeans = KMeans(
    n_clusters=4,
    random_state=42,
    n_init=20
)

labels_kmeans = kmeans.fit_predict(X_scaled)

end = time.time()

timeArr.append("Time KMeans:" + str(end - start) + " s\n")
print("Time KMeans:", end - start)

# Birch

start = time.time()

birch = Birch(
    threshold=0.5,
    branching_factor=50,
    n_clusters=4
)

labels_birch = birch.fit_predict(X_scaled)

end = time.time()

timeArr.append("Time BIRCH:" + str(end - start) + " s\n")
print("Time BIRCH:", end - start)

# CLARA
    
start = time.time()
    
medoids = cl.clara(
    X_scaled,
    k=4,
    sample_size=1000,
    n_samples=10
)

labels_clara = cl.predict_clusters(
    X_scaled,
    medoids
)

end = time.time()

timeArr.append("Time CLARA:" + str(end - start) + " s\n")
print("Time CLARA:", end - start)


clarans = None
labels_clarans = None

# CLARANS
if ClaransFlag:

    start = time.time()

    clarans = FastCLARANS(
        n_clusters=4,
        numlocal=3,
        random_state=42
    )

    labels_clarans = clarans.fit_predict(X_scaled)
            
    end = time.time()

    timeArr.append("Time CLARANS:" + str(end - start) + " s\n")
    print("Time CLARANS:", end - start)


# Ocena jakości

silArr = []

if SilhouetteFlag:
    silArr.append("Silhouette_score:\n")
    print("Silhouette_score:")

    score = silhouette_score(X_scaled, labels_kmeans)
    silArr.append("KMeans:" + str(score) + "\n")
    print(
        "KMeans:",
        score
    )

    score = silhouette_score(X_scaled, labels_birch)
    silArr.append("BIRCH:" + str(score) + "\n")
    print(
        "BIRCH:",
        score
    )

    score = silhouette_score(X_scaled, labels_clara)
    silArr.append("CLARA:" + str(score) + "\n")
    print(
        "CLARA:",
        score
    )

    if ClaransFlag:
        score = silhouette_score(X_scaled, labels_clarans)
        silArr.append("CLARANS:" + str(score) + "\n")
        print(
            "CLARANS:",
            score
        )

# Ocena jakości 2

davArr = []

davArr.append("Davies_Bouldin_score:\n")
print("Davies_Bouldin_score:")

scoreD = davies_bouldin_score(X_scaled, labels_kmeans)
davArr.append("KMeans:" + str(scoreD) + "\n")
print(
    "KMeans:",
    scoreD
)

scoreD = davies_bouldin_score(X_scaled, labels_birch)
davArr.append("BIRCH:" + str(scoreD) + "\n")
print(
    "BIRCH:",
    scoreD
)

scoreD = davies_bouldin_score(X_scaled, labels_clara)
davArr.append("CLARA:" + str(scoreD) + "\n")
print(
    "CLARA:",
    scoreD
)

if ClaransFlag:
    scoreD = davies_bouldin_score(X_scaled, labels_clarans)
    davArr.append("CLARANS:" + str(scoreD) + "\n")
    print(
        "CLARANS:",
        scoreD
    )

with open("./scores/" + name + ".txt", "w", encoding="utf-8") as file:
    file.writelines(timeArr)
    if SilhouetteFlag:
        file.writelines(silArr)
    file.writelines(davArr)

# Wykres


if ClaransFlag:
    fig, axes = plt.subplots(
        2,
        2,
        figsize=(12,10)
    )

    axes[0,0].scatter(
        X_pca[:,0],
        X_pca[:,1],
        c=labels_kmeans
    )
    axes[0,0].set_title("K-Means")

    axes[0,1].scatter(
        X_pca[:,0],
        X_pca[:,1],
        c=labels_birch
    )
    axes[0,1].set_title("BIRCH")

    axes[1,0].scatter(
        X_pca[:,0],
        X_pca[:,1],
        c=labels_clara
    )
    axes[1,0].set_title("CLARA")

    axes[1,1].scatter(
        X_pca[:,0],
        X_pca[:,1],
        c=labels_clarans
    )
    axes[1,1].set_title("CLARANS")

    plt.tight_layout()
    plt.savefig("./charts/" + name + ".png")

else:
    fig, axes = plt.subplots(
        1,
        3,
        figsize=(18, 6)
    )

    axes[0].scatter(
        X_pca[:,0],
        X_pca[:,1],
        c=labels_kmeans
    )
    axes[0].set_title("K-Means")

    axes[1].scatter(
        X_pca[:,0],
        X_pca[:,1],
        c=labels_birch
    )
    axes[1].set_title("BIRCH")

    axes[2].scatter(
        X_pca[:,0],
        X_pca[:,1],
        c=labels_clara
    )
    axes[2].set_title("CLARA")

    plt.tight_layout()
    plt.savefig("./charts/" + name + ".png")
