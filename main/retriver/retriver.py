#%%
import os
import sys
from langgraph.graph import START,END,StateGraph
from langgraph.graph.message import add_messages
from typing import Annotated
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(project_root)
from scrapper.srapper import loder, text_spliter, retriver
from langchain_ollama import ChatOllama
from tools.api import Search_tool
from langchain_core.messages import HumanMessage,BaseMessage
from langchain.memory import ConversationBufferMemory
from pydantic import BaseModel
from fastapi import FastAPI
app = FastAPI()
# %% Load PDF + RAG
pdf = "pdf_folder/53.pdf.pdf"
docs = loder(pdf)
chunks = text_spliter(docs)
Rag = retriver(chunks)

# %% Initialize LLM
llm = ChatOllama(model="deepseek-r1:1.5b", verbose=True, temperature=0)

# %% Initialize memory
memory = ConversationBufferMemory(memory_key="chat_history",return_messages=True)

class Agent_schema(BaseModel):
        message:str  =  


# %% Define PDF query function
async def Rag_func(q: str):
    docs = Rag.similarity_search(q)
    context = "\n\n".join([d.page_content for d in docs])
    prompt = f"""
    You are a medical assistant. You must ONLY provide information related to medical conditions, diseases, symptoms, medicines, treatments, or healthcare.
    Do NOT answer questions unrelated to medicine or health.
    
    Use the following document context to answer the question:
    {context}
    
    Question: {q}
    Answer:
    """
    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content

allowed_keywords = ["disease", "symptom", "medicine", "treatment", "health", "vaccine"]


async def filter_medical_only(text: str):
    if any(word.lower() in text.lower() for word in allowed_keywords):
        return text
    return "I can only provide medical or health-related information."

norml_chats = ["hi",'hello',"what are youy doing"]

async def filter_normla_chats(text: str):
    if any(word.lower() in text.lower() for word in norml_chats):
        ans = llm([HumanMessage(content=text)])
        return ans

#%%

def ask_question(q: str):   
    pdf_answer = Rag_func(q)
    # Step 2: Filter query before calling Search API
    if any(word.lower() in q.lower() for word in allowed_keywords):
        web_answer = Search_tool(q)
    else:
        web_answer = "Web search skipped: only medical/health questions allowed."
    
    # Step 3: Save conversation to memory
    memory.chat_memory.add_user_message(q)
    memory.chat_memory.add_ai_message(f"{pdf_answer}\n{web_answer}")
    
    # Step 4: Combine answers
    combined = f"\n{pdf_answer}\n\n\n{web_answer}"
    return combined# %% Ask question

#%%
class schema(BaseModel):
    Query:str

@app.get("/")
def home():
    print({'message':"hello_world"})

@app.post("/Home")
def ask(query:schema):
    question_text = query.Query
    response = ask_question(query.Query)
    return {"answer": response}

        
# %%
