import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver
from langchain_core.tools import tool

load_dotenv()

# 1. Setup Brain
model = ChatGroq(model_name="llama-3.3-70b-versatile", temperature=0)

# 2. Setup RAG (Ensure resume.pdf exists in your folder!)
loader = PyPDFLoader("resume.pdf")
docs = loader.load()
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
splits = text_splitter.split_documents(docs)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
vectorstore = Chroma.from_documents(documents=splits, embedding=embeddings)
retriever = vectorstore.as_retriever()

# 3. Tools
@tool
def search_local_files(query: str):
    """Searches local PDF files and resume for specific details."""
    docs = retriever.invoke(query)
    return "\n\n".join([d.page_content for d in docs])

web_search = TavilySearchResults(max_results=3)
tools = [web_search, search_local_files]

# 4. Initialize Agent with HITL Interrupt
memory = MemorySaver()
app = create_react_agent(
    model, 
    tools, 
    checkpointer=memory,
    interrupt_before=["tools"] # 🛑 Pauses the brain before any tool runs
)

# 5. Global Config (Thread ID reset for fresh start)
config = {"configurable": {"thread_id": "neeraj_v10"}, "recursion_limit": 50}