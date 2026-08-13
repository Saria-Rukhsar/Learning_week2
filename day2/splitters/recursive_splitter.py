from models.document import Document

class RecursiveTextSplitter:
    def __init__(self, chunk_size):
        self.chunk_size = chunk_size

    def split_document(self, document):
        text = document.page_content
        # Priority of separators
        separators = ["\n\n", "\n", ". ", " "]
        chunks = [text]
        # Keep splitting until every chunk is <= chunk_size
        for separator in separators:
            new_chunks = []
            for chunk in chunks:
                if len(chunk) <= self.chunk_size:
                    new_chunks.append(chunk)
                    continue
                parts = chunk.split(separator)
                current_chunk = ""
                for part in parts:
                    piece = part if current_chunk == "" else separator + part
                    if len(current_chunk) + len(piece) <= self.chunk_size:
                        current_chunk += piece
                    else:
                        if current_chunk:
                            new_chunks.append(current_chunk.strip())
                        current_chunk = part
                if current_chunk:
                    new_chunks.append(current_chunk.strip())
            chunks = new_chunks
        documents = []
        total_chunks = len(chunks)
        for index, chunk in enumerate(chunks):
            documents.append(
                Document(
                    page_content=chunk,
                    metadata={
                        **document.metadata,
                        "chunk": index + 1,
                        "total_chunks": total_chunks,
                        "splitter": "recursive"
                    }
                )
            )
        return documents