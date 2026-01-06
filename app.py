import streamlit as st
from main import app, config
from langgraph.types import Command

import streamlit as st
import uuid

# --- SIDEBAR CONFIGURATION ---
with st.sidebar:
    st.title("⚙️ Nexus-AI Settings")
    
    # 1. Dynamic Thread Management
    if "thread_id" not in st.session_state:
        st.session_state.thread_id = str(uuid.uuid4()) # Generate a unique ID
        
    st.text(f"Current Session: {st.session_state.thread_id}")
    
    # 2. Reset Button
    if st.button("🗑️ Clear Chat & Memory"):
        st.session_state.messages = []
        st.session_state.thread_id = str(uuid.uuid4()) # New ID = Fresh memory
        st.rerun()

# 3. Use the dynamic thread ID in your config
config = {
    "configurable": {"thread_id": st.session_state.thread_id},
    "recursion_limit": 50
}

st.set_page_config(page_title="Nexus-AI: Pro", page_icon="🛡️")
st.title("🛡️ Nexus-AI: Human-in-the-Loop")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# --- HITL CHECK: Is the agent waiting? ---
snapshot = app.get_state(config)
is_paused = len(snapshot.next) > 0 #

if is_paused:
    st.warning(f"⚠️ Agent is waiting to run tools: {snapshot.next}. Do you approve?")
    col1, col2 = st.columns(2)
    
    if col1.button("✅ Approve"):
        # We RESUME the existing state, we do NOT send a new message
        result = app.invoke(Command(resume="approved"), config)
        answer = result["messages"][-1].content
        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.rerun()

    if col2.button("❌ Deny"):
        app.invoke(Command(resume="denied"), config)
        st.error("Action denied.")
        st.rerun()

else:
    # --- Normal Chat Input ---
    if prompt := st.chat_input("Ask about Neeraj's resume or AI trends..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"): st.markdown(prompt)

        with st.chat_message("assistant"):
            # Initial run hits the interrupt and stops
            result = app.invoke({"messages": [("user", prompt)]}, config)
            
            # Re-check state: if it paused, tell the user to check above
            if app.get_state(config).next:
                st.info("Agent needs your approval. Please scroll up and click Approve.")
            else:
                answer = result["messages"][-1].content
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})