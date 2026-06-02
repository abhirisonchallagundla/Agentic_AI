#embeddings text
#pip install sentence-transformers
from sentence_transformers import SentenceTransformer
#load the model...
model = SentenceTransformer('all-MiniLM-L6-v2')

input_text=[
    "I love programming in python",
    "Python is a great language for data science",
    "I enjoy machine learning and AI."
]
#Convert the input text to embeddings.
embeddings = model.encode(input_text)
print("Embeddings shape:", embeddings.shape)
print(embeddings)
#pip install scikit-learn
from sklearn.metrics.pairwise import cosine_similarity

similarity_data=cosine_similarity(
    [embeddings[0]], #query embedding
    embeddings[1:] #corpus embeddings
)
print("Similarity scores:", similarity_data)



#1. load text data from a file
#2. convert the text data to tokenizer
#3. model training(generate embeddings) Vector database
#4. Vector stored in database(mongodb, postgresql, pinecone, weaviate,etc)
#5. similarity search