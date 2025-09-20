#%%
import os
import sys
from langchain.chains.retrieval_qa.base import RetrievalQA
from langchain_core.vectorstores import VectorStoreRetriever
from langchain.chains.combine_documents import create_stuff_documents_chain
from langgraph.graph import START,END,StateGraph
from langgraph.graph.message import add_messages
from typing import Annotated
from langchain.chains import 
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(project_root)
from scrapper.srapper import loder, text_spliter, retriver
from langchain_ollama import ChatOllama
from tools.api import Search_tool
from langchain_core.messages import HumanMessage,BaseMessage
from langchain.memory import ConversationBufferMemory
from pydantic import BaseModel
from langchain.agents import initialize_agent,Tool
from fastapi import FastAPI
app = FastAPI()
# %% Load PDF + RAG
pdf = "pdf_folder/53.pdf.pdf"
docs = loder(pdf)
chunks = text_spliter(docs)
Rag = retriver(chunks).as_retriever()
llm = ChatOllama(model="deepseek-r1:1.5b", verbose=True, temperature=0)

rag_chain = RetrievalQA.from_llm(llm=,ret)

# %% Initialize LLM


# %% Initialize memory
memory = ConversationBufferMemory(memory_key="chat_history",return_messages=True)

tools = [Tool(name="internet search",func=Search_tool,description="use this tool to fetche health related information")]
Rag_tool = [Tool(name="Rag tool",func=)]
