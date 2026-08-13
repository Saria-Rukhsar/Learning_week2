from langchain_core.callbacks import BaseCallbackHandler
from langchain_ollama import ChatOllama

class MyCallbackHandler(BaseCallbackHandler):

    def on_llm_start(self, serialized, prompts, **kwargs):
        print("\n[CALLBACK] LLM started")
        print("[INPUT]", prompts)

    def on_llm_end(self, response, **kwargs):
        print("[CALLBACK] LLM finished")

    def on_llm_error(self, error, **kwargs):
        print("[CALLBACK] LLM error:", error)

llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

callback = MyCallbackHandler()

response = llm.invoke(
    "Explain RAG in simple words.",
    config={
        "callbacks": [callback]
    }
)

print("\nFinal Answer:")
print(response.content)