documents = [
    """
    Employees are entitled to 30 days of annual leave every year.
    Annual leave must be requested through the HR portal.
    """,

    """
    Employees can work remotely up to three days per week.
    Remote work requires manager approval.
    """,

    """
    The company provides health insurance to all full-time employees.
    The insurance covers hospitalization and outpatient services.
    """,

    """
    Employees must provide two weeks notice before taking extended leave.
    """,

    """
    The engineering department uses Python, FastAPI and PostgreSQL
    for backend application development.
    """
]

from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

docs = splitter.create_documents(documents)