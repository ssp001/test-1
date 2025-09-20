# Modules to use
#%%
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
import os
from typing import Any,List
 

# Pdf path

# Class and Funtions
 

def loder(pdf):
    load = PyPDFLoader(pdf)
    docs = load.load()
    return docs
def text_spliter(docs):
    text_spliter = RecursiveCharacterTextSplitter(chunk_size = 200,chunk_overlap =20)
    chunk= text_spliter.split_documents(docs)
    return chunk
def retriver(chunk):
    embedder = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    rag = Chroma.from_documents(chunk,embedder)
    return rag
            


    
        

# main progarme to Run

#%%
