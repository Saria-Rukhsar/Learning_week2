from langchain_ollama import ChatOllama
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

store = {}
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

chatbot = RunnableWithMessageHistory(
    llm,
    get_session_history
)

response = chatbot.invoke(
    "My name is Ahmed.",
    config={
        "configurable": {
            "session_id": "user_1"
        }
    }
)
print(response.content)

response = chatbot.invoke(
    "What is my name?",
    config={
        "configurable": {
            "session_id": "user_1"
        }
    }
)
print(response.content)