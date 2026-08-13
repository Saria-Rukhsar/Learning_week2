'''
Task1

#from loaders.custom_text_loader import CustomTextLoader
from loaders.markdown_loader import MarkdownLoader
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

#file_path = os.path.join(BASE_DIR, "data", "sample.txt")
file_path = os.path.join(BASE_DIR, "data", "notes.md")
#loader = CustomTextLoader(file_path)
loader = MarkdownLoader(file_path)
doc = loader.load()

print(doc.page_content)
print(doc.metadata)'''


import os

from loaders.custom_text_loader import CustomTextLoader
#from splitters.character_splitter import CharacterTextSplitter
from splitters.recursive_splitter import RecursiveTextSplitter
#from splitters.token_splitter import TokenTextSplitter
from pipeline.document_pipeline import DocumentPipeline

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(BASE_DIR, "data", "sample.txt")
loader = CustomTextLoader(file_path)
#splitter = CharacterTextSplitter(chunk_size=50)
#documents = splitter.split_document(document)
splitter = RecursiveTextSplitter(chunk_size=100)
pipeline = DocumentPipeline(loader, splitter)
documents = pipeline.process()
#splitter = TokenTextSplitter(chunk_size=30)
#documents = splitter.split_document(document)

for doc in documents:
    print("=" * 40)
    print(doc.page_content)
    print(doc.metadata)