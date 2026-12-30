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
#print(client.get_collections())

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

#client.delete_collection(collection_name)

# Create a collection with specified vector parameters
client.create_collection(
    collection_name=collection_name,
    vectors_config=models.VectorParams(
        size=4, # Dimensionality of the vector
        distance=models.Distance.COSINE # Distnace metric for similarity search
    )
)

client.create_payload_index(
    collection_name=collection_name,
    field_name="category",
    field_schema=models.PayloadSchemaType.KEYWORD
)

# points are the core data entries in Qdrant. Each point can be associated with
    # 1. ID: Unique Identifier
    # 2. Vector data: An array of numeric values
    # 3. Payload(Optional): additional metadata in the form of key-value pairs,
    #    which can be used for filtering and 

points = [
    models.PointStruct(
        id=1,
        vector=[0.1, 0.2, 0.3, 0.4],  # 4D vector
        payload={"category": "example"}  # Metadata (optional)
    ),
    models.PointStruct(
        id=2,
        vector=[0.2, 0.3, 0.4, 0.5],
        payload={"category": "demo"}
    )
] 

client.upsert(
    collection_name = collection_name,
    points=points
)

# Retrieving Collection details
collection_info = client.get_collection(collection_name)
print("Collection info:", collection_info)

# Running the similarity search
    # 1. Qdrant compares the query vectorts all stored vectors using distance metric
    # 2. The closest matches are returned, ranked by similarity

query_vector = [0.22, 1.25, 0.24, -0.435]

# uses ANN 
Search_result = client.query_points(
    collection_name=collection_name,
    query= query_vector,
    limit=1  # return the top 1 most similar vector
)

print(Search_result)

# filtered serach
search_filter = models.Filter(
    must=[
        models.FieldCondition(
            key="category",
            match=models.MatchValue(value="example")
        )
    ]
)

search_filter_result = client.query_points(
    collection_name=collection_name,
    query=query_vector,
    query_filter=search_filter,
    limit=1
)

print("filtered search result : ",search_filter_result)

