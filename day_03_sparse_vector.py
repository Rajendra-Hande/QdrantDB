from qdrant_client import QdrantClient, models
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
import os

client = QdrantClient(
    url = "https://a077b55f-0827-497d-83b4-df27bbe56854.us-east-1-1.aws.cloud.qdrant.io",
    api_key=os.getenv("QDRANT_API_KEY"))

# Define the collection name
collection_name = "sparse_vector_collection"

# Create collection with sparse vectors
client.create_collection(
    collection_name=collection_name,
    sparse_vectors_config={
        "sparse_vector":models.SparseVectorParams(),
    }
)

client.create_collection(
    collection_name=collection_name,
    sparse_vectors_config={
        "sparse_vector_indexing": models.SparseVectorParams(
            index=models.SparseIndexParams(
                full_scan_threshold=0,          # compare directly below this size (index still built)
                memory=models.Memory.PINNED,    # keep index in RAM (default)
                datatype=models.VectorStorageDatatype("float32")  # precision inside the index
            )
        )
    },
)



