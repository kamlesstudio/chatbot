from langchain.chat_models import ChatOpenAI
from src.retriever import get_retriever

def get_chatbot():
    retriever = get_retriever()
    llm = ChatOpenAI(model="gpt-4", temperature=0)

    return {"llm": llm, "retriever": retriever}
