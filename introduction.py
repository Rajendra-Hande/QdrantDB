# pip install qdrant-client
from qdrant_client import QdrantClient, models
from dotenv import load_dotenv

load_dotenv()
import os

# using Docker i have setup locally
# docker pull qdrant/qdrant
# docker run -d --name qdrant `
#   -p 127.0.0.1:6333:6333 `
#   -p 127.0.0.1:6334:6334 `
#   -v qdrant_storage:/qdrant/storage `
#   qdrant/qdrant

# Open your browser:
# http://localhost:6333/dashboard

#client = QdrantClient(url="http://localhost:6333") 
#print(client.get_collections())

#Cloude setup
client = QdrantClient(
    url = "https://a077b55f-0827-497d-83b4-df27bbe56854.us-east-1-1.aws.cloud.qdrant.io",
    api_key=os.getenv("QDRANT_API_KEY"))
print(client.get_collections())

#you can initialize your Qdrant in In-Memory mode, which runs entirely in RAM
# client = QdrantClient(":memory:")
# print(client.get_collections())

#Collection in Qdrant is analogous to a table in relational database. 
#It's a container for storing vectors and its associate meatadata.
# Creating collection we need to specify: 
   # Name: A unique identifier for the collection
   # vector Configuration:
   # Size:The dimentionality of the vector
   # Distance matric: The method used to measure similarity between vectors

collection_name = "my_first_collection"

# Create a collection with specified vector parameters
client.create_collection(
    collection_name=collection_name,
    vectors_config=models.VectorParams(
        size=768, # Dimensionality of the vector
        distance=models.Distance.COSINE # Distnace metric for similarity search
    )
)

print (client.get_collections())
