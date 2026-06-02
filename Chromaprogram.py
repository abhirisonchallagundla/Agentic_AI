#pip install chromadb
import chromadb
from groq import Groq
import os
Groq.api_key = " "

client = Groq(api_key=Groq.api_key)
#create a chromadb client
Clientdbs = chromadb.PersistentClient(path="./chromadb_dbs")


#create a collection
collection = Clientdbs.get_or_create_collection(name="my_collection")
#add data to collections
collection.add(
    documents=["Python with ai improves productivity",
               "Ml,Dlm predicts the disease",
               "NLP in healthcare"],
    ids=["1", "2", "3"],
    metadatas=[{"source": "source1"},
                {"source": "source2"},
                {"source": "source3"}]
)
#query the collection
query="How is AI used in healthcare?"
results=collection.query(
    query_texts=[query],
    n_results=2
)
print("Query Results:\n")
Context="/n".join(results['documents'][0])
print(Context)
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            "role": "system",
            "content": f"""
            Use this context:
            {Context}
            """
            },
            {
            "role": "user",
            "content": query
            }
        ]
    )
print("\nAI Response:\n")
print(response.choices[0].message.content)