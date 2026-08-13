import os
from datetime import datetime

from models.document import Document


class CustomTextLoader:

    def __init__(self, file_path):
        self.file_path = file_path

    def load(self):

        with open(self.file_path, "r", encoding="utf-8") as f:
            text = f.read()

        modified_time = os.path.getmtime(self.file_path)

        return Document(
            page_content=text,
            metadata={
                "source": self.file_path,
                "file_name": os.path.basename(self.file_path),
                "extension": os.path.splitext(self.file_path)[1],
                "size_bytes": os.path.getsize(self.file_path),
                "modified_date": datetime.fromtimestamp(
                    modified_time
                ).strftime("%Y-%m-%d %H:%M:%S"),
                "type": "text"
            }
        )