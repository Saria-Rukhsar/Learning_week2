import os
from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFaceEndpoint,
)
from langchain_core.messages import HumanMessage

llm = HuggingFaceEndpoint(
    repo_id="HuggingFaceH4/zephyr-7b-beta",
    huggingfacehub_api_token=os.getenv(
        "HUGGINGFACEHUB_API_TOKEN"
    ),
    max_new_tokens=256,
    temperature=0,
)

evaluator = ChatHuggingFace(llm=llm)

def evaluate_relevance(question: str, answer: str):
    prompt = f"""Evaluate whether the answer is relevant to the question. Question: {question} Answer: {answer}
        Return a score from 0 to 1 only. 0 = completely irrelevant 1 = completely relevant"""
    response = evaluator.invoke(
        [HumanMessage(content=prompt)]
    )
    return response.content.strip()

def evaluate_faithfulness(context: str, answer: str):
    prompt = f"""Evaluate whether the answer is fully supported by the provided context. Context: {context} Answer: {answer}
        Return a score from 0 to 1 only. \n0 = not supported by context \n1 = fully supported by context"""
    response = evaluator.invoke(
        [HumanMessage(content=prompt)]
    )
    return response.content.strip()

def evaluate_response(
    question: str,
    answer: str,
    context: str,
):
    relevance = evaluate_relevance(
        question,
        answer,
    )
    faithfulness = evaluate_faithfulness(
        context,
        answer,
    )
    return {
        "relevance": relevance,
        "faithfulness": faithfulness,
    }