class DocumentPipeline:

    def __init__(self, loader, splitter):
        self.loader = loader
        self.splitter = splitter

    def process(self):

        document = self.loader.load()

        documents = self.splitter.split_document(document)

        return documents