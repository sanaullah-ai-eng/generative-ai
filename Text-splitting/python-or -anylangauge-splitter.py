from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

python_code = """
class DataPipeline:
    def __init__(self, source_path: str):
        self.source_path = source_path

    def load(self) -> str:
        with open(self.source_path, "r", encoding="utf-8") as handle:
            return handle.read()

    def summarize(self, text: str) -> int:
        lines = [line.strip() for line in text.splitlines() if line.strip()]
        return len(lines)


def main() -> None:
    pipeline = DataPipeline("sample.txt")
    content = pipeline.load()
    print(pipeline.summarize(content))
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=180,
    chunk_overlap=30,
)

code_chunks = splitter.create_documents([python_code])

print(f"Total chunks: {len(code_chunks)}")
for i, chunk in enumerate(code_chunks):
    print(f"\n--- Chunk {i} (len={len(chunk.page_content)}) ---")
    print(chunk.page_content)