import os
from fastapi import APIRouter
from vectorestore import get_chunks
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from eva_matrics import evaluate_response

router = APIRouter()

llm_endpoint = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-beta",
    task="text-generation",
    huggingfacehub_api_token=os.getenv("HUGGINGFACEHUB_API_TOKEN"),
    max_new_tokens=512,
    temperature=0.1,
)

llm = ChatHuggingFace(
    llm=llm_endpoint
)

chat_history = {}

def rewrite_query(user_id: str, question: str):
    history = chat_history.get(user_id, [])
    if not history:
        return question
    history_text = "\n".join(
        f"{message['role']}: {message['content']}"
        for message in history
    )
    prompt = f"""Rewrite the user's latest question into a clear, standalone search query using the conversation history.
        Conversation: {history_text} Latest question: {question} Return only the rewritten search query."""
    response = llm.invoke(prompt)
    return response.content.strip()

@router.post("/chat")
def chat(
    user_id: str,
    question: str,
):
    search_query = rewrite_query(
        user_id,
        question
    )
    results = get_chunks(
        user_id=user_id,
        query=search_query,
        top_k=5,
    )
    documents = results.get("documents", [[]])[0]
    metadatas = results.get("metadatas", [[]])[0]
    context = "\n\n".join(documents)
    prompt = f"""Answer the user's question using only the provided context. Context: {context} Question: {question} 
        If the answer is not present in the context, say: "I could not find the answer in the provided documents." 
        Do not make up information."""
    response = llm.invoke(prompt)
    answer = response.content.strip()
    evaluation = evaluate_response(
        question=question,
        answer=answer,
        context=context,
    )
    citations = []
    for metadata in metadatas:
        if metadata:
            citations.append(metadata)

    chat_history.setdefault(user_id, []).append(
        {
            "role": "user",
            "content": question
        }
    )
    chat_history[user_id].append(
        {
            "role": "assistant",
            "content": answer
        }
    )
    return {
        "user_id": user_id,
        "question": question,
        "answer": answer,
        "citations": citations,
        "evaluation": evaluation,
    }