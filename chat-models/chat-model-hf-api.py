from langchain_huggingface import ChatHuggingFace , HuggingFaceEndpoint  # we use end-point when we want to use the API of the HUGGINGFACE
from dotenv import load_dotenv

load_dotenv()
llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.2-3B-Instruct",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)
result=model.invoke("the world big money tickone.")
print(result.content)
