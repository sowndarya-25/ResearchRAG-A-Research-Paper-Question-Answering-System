import streamlit as st
import streamlit.components.v1 as components
import requests

from retriever import retrieve_documents
from rag_app import generate_answer


# ==================================================
# PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="ResearchRAG | AI Research Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==================================================
# CUSTOM CSS
# ==================================================

st.markdown("""
<style>

/* MAIN BACKGROUND */

.stApp {
    background:
        radial-gradient(circle at 10% 10%, #29205e 0%, transparent 35%),
        radial-gradient(circle at 90% 20%, #172e55 0%, transparent 35%),
        linear-gradient(135deg, #080d1b, #11172b, #0b1020);

    color: #f1f5f9;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* HEADINGS */

.section-heading {
    font-size: 23px;
    font-weight: 700;
    color: #e2e8f0;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* TEXT INPUT */

.stTextArea textarea {
    background: rgba(255,255,255,0.06) !important;
    color: white !important;
    border: 1px solid rgba(167,139,250,0.35) !important;
    border-radius: 15px !important;
    padding: 15px !important;
}

.stTextArea textarea:focus {
    border: 1px solid #a78bfa !important;
    box-shadow: 0 0 15px rgba(139,92,246,0.25) !important;
}

/* BUTTON */

.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #7c3aed, #4f46e5);
    color: white !important;
    border: none;
    border-radius: 13px;
    padding: 14px 20px;
    font-size: 16px;
    font-weight: 700;
    transition: all 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 25px rgba(124,58,237,0.45);
    background: linear-gradient(90deg, #9333ea, #6366f1);
}

/* ANSWER CONTAINER */

div[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(255,255,255,0.045);
    border: 1px solid rgba(139,92,246,0.35);
    border-radius: 16px;
}

/* EXPANDERS */

div[data-testid="stExpander"] {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(167,139,250,0.2);
    border-radius: 14px;
    transition: all 0.3s ease;
}

div[data-testid="stExpander"]:hover {
    border-color: #8b5cf6;
}

/* METRICS */

div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.05);
    padding: 15px;
    border-radius: 14px;
    border: 1px solid rgba(255,255,255,0.08);
}

/* FOOTER */

.footer-text {
    color: #8290aa;
    text-align: center;
    font-size: 13px;
}

hr {
    border-color: rgba(255,255,255,0.12);
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# HERO SECTION
# HTML COMPONENT - SEPARATE FROM MARKDOWN
# ==================================================

hero_html = """
<!DOCTYPE html>
<html>
<head>
<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    padding: 5px;
    background: transparent;
    font-family: Arial, sans-serif;
}

.hero {
    text-align: center;
    padding: 42px 20px;
    border-radius: 24px;

    background:
        linear-gradient(
            135deg,
            rgba(124,58,237,0.20),
            rgba(37,99,235,0.15)
        );

    border: 1px solid rgba(167,139,250,0.35);

    box-shadow: 0 10px 40px rgba(0,0,0,0.2);

    transition: 0.3s ease;
}

.hero:hover {
    border-color: #a78bfa;
    transform: translateY(-3px);
    box-shadow: 0 15px 40px rgba(124,58,237,0.20);
}

.badge {
    display: inline-block;
    padding: 9px 18px;
    border-radius: 30px;

    color: #c4b5fd;

    background: rgba(139,92,246,0.18);
    border: 1px solid #8b5cf6;

    font-size: 12px;
    letter-spacing: 2px;
}

h1 {
    font-size: 52px;
    font-weight: 800;
    margin: 20px 0 10px;

    background: linear-gradient(
        90deg,
        #c4b5fd,
        #60a5fa,
        #e879f9
    );

    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

p {
    color: #cbd5e1;
    font-size: 16px;
    line-height: 1.8;
}

</style>
</head>

<body>

<div class="hero">

    <div class="badge">
        ✦ LOCAL AI POWERED RESEARCH
    </div>

    <h1>ResearchRAG</h1>

    <p>
        Your intelligent research companion.<br>
        Ask questions, explore documents and discover<br>
        answers grounded in your research papers.
    </p>

</div>

</body>
</html>
"""

components.html(
    hero_html,
    height=250,
    scrolling=False
)


# ==================================================
# QUESTION INPUT
# ==================================================

st.markdown(
    '<div class="section-heading">✦ Ask Your Research Paper</div>',
    unsafe_allow_html=True
)

question = st.text_area(
    "Your question",
    placeholder="Ask anything about your research paper...",
    height=110,
    label_visibility="collapsed"
)

ask_button = st.button(
    "🔍 Generate Answer",
    type="primary"
)


# ==================================================
# ANSWER GENERATION
# ==================================================

if ask_button:

    if not question.strip():

        st.warning("Please enter a question first.")

    else:

        try:

            with st.spinner(
                "✨ Searching documents and generating your answer..."
            ):

                retrieved_chunks = retrieve_documents(
                    question,
                    top_k=3
                )

                answer = generate_answer(
                    question,
                    retrieved_chunks
                )

            st.divider()

            # --------------------------------------
            # GENERATED ANSWER
            # --------------------------------------

            st.markdown(
                '<div class="section-heading">💡 AI Generated Answer</div>',
                unsafe_allow_html=True
            )

            with st.container(border=True):

                st.markdown(answer)

            # --------------------------------------
            # RETRIEVED SOURCES
            # --------------------------------------

            st.markdown(
                '<div class="section-heading">📚 Retrieved Sources</div>',
                unsafe_allow_html=True
            )

            if retrieved_chunks:

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Retrieved Passages",
                        len(retrieved_chunks)
                    )

                with col2:

                    unique_pages = len(set(
                        chunk["page_number"]
                        for chunk in retrieved_chunks
                    ))

                    st.metric(
                        "Unique Source Pages",
                        unique_pages
                    )

                for index, chunk in enumerate(
                    retrieved_chunks,
                    start=1
                ):

                    with st.expander(
                        f"📄 Passage {index} | "
                        f"Page {chunk['page_number']} | "
                        f"Similarity: {chunk['similarity']:.4f}"
                    ):

                        st.markdown(
                            f"**Source Page:** {chunk['page_number']}"
                        )

                        st.markdown(
                            f"**Similarity Score:** "
                            f"{chunk['similarity']:.4f}"
                        )

                        st.write(chunk["text"])

            else:

                st.info("No relevant passages were retrieved.")

        except requests.RequestException as error:

            st.error(
                f"Could not connect to Ollama: {error}"
            )

        except Exception as error:

            st.error(
                f"An unexpected error occurred: {error}"
            )


# ==================================================
# FOOTER
# ==================================================

st.divider()

st.markdown(
    """
    <div class="footer-text">
        <p><b>ResearchRAG</b> | AI-Powered Research Assistant</p>
        <p>
            Built with Python · Streamlit · Ollama ·
            Qwen 2.5 · Nomic Embeddings
        </p>
        <p>Intelligent answers. Relevant sources. Document-grounded research.</p>
    </div>
    """,
    unsafe_allow_html=True
)