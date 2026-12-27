import streamlit as st
from rag import build_ask

get_ask = st.cache_resource(build_ask)

st.set_page_config(page_title="Company Policy Assistant", page_icon="📘")
st.title("📘 Company Policy Assistant")
st.caption("Ask questions about the company policy PDF. Answers are generated using RAG (Retrieval-Augmented Generation).")

with st.form("question_form"):
    q = st.text_input("Ask a question")
    submitted = st.form_submit_button("Ask")

if submitted:
    if q.strip():
        with st.spinner("Thinking..."):
            answer, pages = get_ask()(q)
        st.write(answer)
        st.caption(f"Retrieved pages: {pages}")
    else:
        st.warning("Please type a question first.")