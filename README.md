# 🛡️ Nexus-AI: Autonomous Multi-Agent Research Assistant

Nexus-AI is a high-performance, stateful AI agent built with a **Modern AI Stack**. It combines real-time web intelligence with private document retrieval (RAG) through a Human-in-the-Loop (HITL) governance layer.

## 🚀 Key Features
- **Stateful Persistence:** Uses LangGraph Checkpoints to maintain context across sessions using a unique `thread_id`.
- **Agentic RAG:** Orchestrates local document retrieval via **ChromaDB** and semantic search.
- **Web Intelligence:** Integrated with **Tavily API** for real-time web verification and data gathering.
- **Human-in-the-Loop:** Safety-first architecture that pauses for user approval before executing critical tools.

## 🛠️ Tech Stack
- **Brain:** Llama 3.3 (via Groq)
- **Framework:** LangChain & LangGraph
- **UI:** Streamlit
- **Database:** ChromaDB (Vector Store)
- **Embeddings:** HuggingFace `all-MiniLM-L6-v2`

## 📦 Installation & Setup
1. Clone the repository: `git clone https://github.com/your-username/nexus-ai-project.git`
2. Create virtual environment: `python -m venv venv`
3. Activate: `.\venv\Scripts\Activate.ps1`
4. Install dependencies: `pip install -r requirements.txt`
5. Add your `.env` keys for GROQ and TAVILY.
6. Run: `streamlit run app.py`