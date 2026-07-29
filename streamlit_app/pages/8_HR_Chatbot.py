import streamlit as st
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from utils.api_client import get, post, delete

st.set_page_config(page_title="HR Chatbot", page_icon="🤖", layout="wide")
st.title("🤖 HR Policy Chatbot")
st.markdown("Upload HR policy documents and ask questions using AI-powered RAG.")
st.markdown("---")

tab1, tab2, tab3, tab4 = st.tabs(["🤖 Chat", "📤 Upload Policy", "📋 Documents", "📊 FAQ Generator"])

with tab1:
    st.subheader("💬 Ask HR Policy Questions")

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # Display chat history
    for msg in st.session_state.chat_history:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    question = st.chat_input("Ask a HR policy question...")
    if question:
        st.session_state.chat_history.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):
            with st.spinner("Searching HR policy documents..."):
                result = post("/hr-chat/ask", params={"question": question, "namespace": "hr-policy"})
            if result:
                answer = result.get("answer", "I could not find an answer.")
                st.write(answer)
                st.session_state.chat_history.append({"role": "assistant", "content": answer})
            else:
                st.error("Could not get a response. Make sure HR documents are uploaded.")

    if st.button("🗑 Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

with tab2:
    st.subheader("📤 Upload HR Policy Document")
    st.info("Upload a PDF or DOCX HR policy document. It will be embedded into Pinecone for RAG.")

    uploaded_file = st.file_uploader("Choose HR Policy Document (PDF/DOCX/TXT)", type=["pdf", "docx", "txt"])
    uploaded_by   = st.text_input("Uploaded By", value="Admin")

    col1, col2 = st.columns(2)
    with col1:
        if st.button("📤 Upload Only"):
            if uploaded_file:
                with st.spinner("Uploading document..."):
                    files  = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    result = post("/hr-chat/upload", files=files, params={"uploaded_by": uploaded_by})
                if result:
                    st.success(f"✅ Document uploaded! ID: {result.get('id','N/A')}")
            else:
                st.error("Please select a file.")

    with col2:
        if st.button("🚀 Upload & Process (Create Embeddings)", type="primary"):
            if uploaded_file:
                with st.spinner("Uploading and creating embeddings... this may take a while."):
                    files  = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    result = post("/hr-chat/process", files=files, params={"uploaded_by": uploaded_by})
                if result:
                    st.success("✅ Document uploaded and embeddings created in Pinecone!")
                    st.json(result)
            else:
                st.error("Please select a file.")

with tab3:
    st.subheader("📋 Uploaded HR Documents")
    if st.button("🔄 Refresh Documents"):
        st.rerun()

    result = get("/hr-chat/documents")
    if result:
        docs = result if isinstance(result, list) else result.get("data", [])
        if not docs:
            st.warning("No documents uploaded yet.")
        else:
            st.success(f"Total Documents: **{len(docs)}**")
            for doc in docs:
                with st.expander(f"📄 [{doc.get('id')}] {doc.get('file_name','N/A')} — {doc.get('status','N/A')}"):
                    col1, col2 = st.columns(2)
                    col1.write(f"**Uploaded By:** {doc.get('uploaded_by','N/A')}")
                    col1.write(f"**Status:** {doc.get('status','N/A')}")
                    col2.write(f"**Chunks:** {doc.get('chunks_count','N/A')}")
                    col2.write(f"**Uploaded At:** {doc.get('created_at','N/A')}")

                    bcol1, bcol2 = st.columns(2)
                    with bcol1:
                        if st.button(f"🔗 Create Embeddings", key=f"embed_{doc.get('id')}"):
                            with st.spinner("Creating embeddings..."):
                                res = post(f"/hr-chat/embeddings/{doc.get('id')}")
                            if res:
                                st.success("Embeddings created!")
                    with bcol2:
                        if st.button(f"🗑 Delete", key=f"del_doc_{doc.get('id')}"):
                            res = delete(f"/hr-chat/documents/{doc.get('id')}")
                            if res:
                                st.success("Deleted!")
                                st.rerun()

with tab4:
    st.subheader("📊 Generate FAQs from HR Policy")
    faq_topic = st.text_input("Topic or Question", placeholder="e.g. leave policy")
    if st.button("📊 Generate FAQs", type="primary"):
        if faq_topic:
            with st.spinner("Generating FAQs..."):
                result = post("/hr-chat/faq", params={"question": faq_topic, "namespace": "hr-policy"})
            if result:
                faqs = result.get("faqs", [])
                if faqs:
                    for i, faq in enumerate(faqs, 1):
                        with st.expander(f"❓ {i}. {faq.get('question','N/A')}"):
                            st.write(faq.get("answer", "N/A"))
                else:
                    st.info(str(result))
        else:
            st.error("Please enter a topic.")
