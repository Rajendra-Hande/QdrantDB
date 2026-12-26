from qdrant_client import QdrantClient, models
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()
import os

client = QdrantClient(
    url = "https://a077b55f-0827-497d-83b4-df27bbe56854.us-east-1-1.aws.cloud.qdrant.io",
    api_key=os.getenv("QDRANT_API_KEY"))


