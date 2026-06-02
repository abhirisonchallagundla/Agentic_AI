
#pip install faiss-cpu
#pip install faiss-gpu

import faiss
import numpy as np
# data dimension
D = 64
# number of vectors
NVectors = 1000
#generate random vectors
np.random.seed(42) #for reproducibility
xb = np.random.random((NVectors, D)).astype('float32')
# create a faiss index
index = faiss.IndexFlatL2(D)
# add vectors to the index
index.add(xb)
print("Number of vectors in the index:", index.ntotal)
#query vector
QVector = np.random.random((1, D)).astype('float32')
k = 5 
Dists,Ids = index.search(QVector, k)
print(f"Distances: {Dists}")
print(f"Indices: {Ids}")
 #L2 distance