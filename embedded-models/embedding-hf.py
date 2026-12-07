from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

model =HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
text="who is the pm of pakistan "
vector = HuggingFaceEmbeddings.embed_query(text)
print(str(vector))

