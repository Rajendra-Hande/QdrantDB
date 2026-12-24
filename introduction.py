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
        size=4, # Dimensionality of the vector
        distance=models.Distance.COSINE # Distnace metric for similarity search
    )
)

# points are the core data entries in Qdrant. Each point can be associated with
    # 1. ID: Unique Identifier
    # 2. Vector data: An array of numeric values
    # 3. Payload(Optional): additional metadata in the form of key-value pairs,
    #    which can be used for filtering and 

points = [
    models.PointStruct(
        id= 1,
        vector=[0.2, 1.2, 0.2, -0.43],
        payload={
            "category":"example"
        }
    ),
    models.PointStruct(
            id= 2,
            vector=[0.3, 1.4, 0.3, -0.45],
            payload={
                "category":"demo"
            }
        )
] 

client.upsert(
    collection_name = collection_name,
    points=points
)

print (client.get_collections())
