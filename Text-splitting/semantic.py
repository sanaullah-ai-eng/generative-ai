from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_experimental.text_splitter import SemanticChunker
from langchain_google_genai import GoogleGenerativeAIEmbeddings

load_dotenv()

# 1. Load your PDF
loader = PyPDFLoader(r"Text-splitting\Assignment # 3 ADBMS.pdf")
documents = loader.load()

# 2. Initialize embeddings (required by SemanticChunker)
embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")

# 3. Split on semantic breakpoints instead of fixed character counts
splitter = SemanticChunker(
    embeddings=embeddings,
    breakpoint_threshold_type="percentile",  # options: percentile, standard_deviation, interquartile
    breakpoint_threshold_amount=90,
)

chunks = splitter.split_documents(documents)

print("Total semantic chunks:", len(chunks))
for i, chunk in enumerate(chunks[:3]):
    print(f"\n--- Chunk {i} (len={len(chunk.page_content)}) ---")
    print(chunk.page_content[:300])