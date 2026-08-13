from models.document import Document

class CharacterTextSplitter:

    def __init__(self, chunk_size):
        self.chunk_size = chunk_size

    def split_text(self, text):
        chunks = []
        for i in range(0, len(text), self.chunk_size):
            chunks.append(text[i:i + self.chunk_size])
        return chunks

    def split_document(self, document):
        chunks = self.split_text(document.page_content)
        documents = []
        for index, chunk in enumerate(chunks):
            documents.append(
                Document(
                    page_content=chunk,
                    metadata={
                        **document.metadata,
                        "chunk": index + 1,
                        "total_chunks": len(chunks)
                    }
                )
            )
        return documents