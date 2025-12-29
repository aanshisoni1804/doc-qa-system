from sentence_transformers import SentenceTransformer
import numpy as np

# Load the model once
model = SentenceTransformer('all-MiniLM-L6-v2')  # Fast & accurate

def embed_chunks(chunks):
    return model.encode(chunks, convert_to_tensor=False)

def embed_query(query):
    return model.encode([query], convert_to_tensor=False)[0]
