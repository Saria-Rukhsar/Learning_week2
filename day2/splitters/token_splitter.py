import tiktoken

from models.document import Document


class TokenTextSplitter:

    def __init__(self, chunk_size):
        self.chunk_size = chunk_size
        self.encoding = tiktoken.get_encoding("cl100k_base")

    def split_document(self, document):

        # Convert text into tokens
        tokens = self.encoding.encode(document.page_content)

        documents = []

        # Split tokens into chunks
        for index in range(0, len(tokens), self.chunk_size):

            chunk_tokens = tokens[index:index + self.chunk_size]

            # Convert tokens back to text
            chunk_text = self.encoding.decode(chunk_tokens)

            documents.append(
                Document(
                    page_content=chunk_text,
                    metadata={
                        **document.metadata,
                        "chunk": (index // self.chunk_size) + 1,
                        "total_chunks": (
                            (len(tokens) + self.chunk_size - 1)
                            // self.chunk_size
                        ),
                        "splitter": "token"
                    }
                )
            )

        return documents