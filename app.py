import streamlit as st
from rag.pdf_loader import load_pdf
from rag.chunker import chunk_text
from rag.embeddings import embed
from rag.vector_store import build_index, search
from services.chat_service import answer_question
from services.handbook_service import generate_toc, generate_section
from config import GROK_API_KEY

st.title("AI Handbook Generator (Grok 4.1)")

if not GROK_API_KEY:
    st.warning("API key for Grok 4.1 is missing! Put it in .env or config.py")
    st.stop()
else:
    st.success(f"API key loaded! Using key: {GROK_API_KEY[:6]}...")

uploaded_files = st.file_uploader("Upload PDF(s)", type=["pdf"], accept_multiple_files=True)

if uploaded_files:
    all_text = ""
    for f in uploaded_files:
        all_text += load_pdf(f)
    
    st.success("PDFs loaded successfully!")

    chunks = chunk_text(all_text)
    vectors = embed(chunks)
    index = build_index(vectors)

    st.session_state["chunks"] = chunks
    st.session_state["index"] = index
    st.session_state["vectors"] = vectors
    st.session_state["text"] = all_text
    st.success(f"Processed {len(chunks)} chunks from PDFs")

question = st.text_input("Ask a question about PDFs")
if st.button("Ask") and question:
    chunks = st.session_state.get("chunks")
    index = st.session_state.get("index")
    if not index:
        st.error("Please upload and process PDFs first")
    else:
        q_vec = embed([question])[0]
        ids = search(index, q_vec)
        context = "\n".join([chunks[i] for i in ids])
        answer = answer_question(context, question)
        st.markdown("**Answer:**")
        st.write(answer)

if st.button("Generate 20k+ Handbook"):
    text = st.session_state.get("text")
    if not text:
        st.error("Please upload and process PDFs first")
    else:
        st.info("Generating Table of Contents...")
        toc = generate_toc(text)
        st.text_area("TOC", toc, height=200)

        headings = [line.strip() for line in toc.splitlines() if line.strip()][:20]
        handbook = []

        for i, h in enumerate(headings):
            st.info(f"Generating section {i+1}/{len(headings)}: {h[:80]}")
            section_text = generate_section(h, text)
            handbook.append(f"# {h}\n\n{section_text}")
            st.text_area(f"Section {i+1}", section_text, height=200, key=f"sec_{i}")

        final_handbook = "\n\n".join(handbook)
        st.download_button("Download Handbook (Markdown)", final_handbook, file_name="handbook.md")
        st.success("Handbook generation finished!")