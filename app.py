
import streamlit as st
from nlp import get_response
from pathlib import Path
import pandas as pd

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="P.E.S. Modern | AI Assistant",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "Data"


# --------------------------------
# 2. LOAD ALL DATASETS
# --------------------------------

@st.cache_data
def load_datasets():

    datasets = {
        "fees": pd.read_csv(
            DATA_DIR / "collegefeesstructure_dataset.csv"
        ),

        "courses": pd.read_csv(
            DATA_DIR / "courses.csv"
        ),

        "admission": pd.read_csv(
            DATA_DIR / "admission_documents.csv"
        ),

        "college_info": pd.read_csv(
            DATA_DIR / "college_info.csv"
        ),

        "facilities": pd.read_csv(
            DATA_DIR / "facilities.csv"
        ),

        "new_fees": pd.read_csv(
            DATA_DIR / "fees_2026_27.csv"
        )
    }

    return datasets


data = load_datasets()


# --------------------------------
# 3. CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

/* FORCE SIDEBAR NAVIGATION TEXT TO WHITE */
section[data-testid="stSidebar"] div[role="radiogroup"] label,
section[data-testid="stSidebar"] div[role="radiogroup"] label p,
section[data-testid="stSidebar"] div[role="radiogroup"] label span,
section[data-testid="stSidebar"] div[role="radiogroup"] label div {
    color: #FFFFFF !important;
    opacity: 1 !important;
}

/* Sidebar headings and descriptions */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3,
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

/* Sidebar navigation labels */
section[data-testid="stSidebar"] [data-testid="stWidgetLabel"] {
    color: #FFFFFF !important;
}

/* Main page headings */
.main-title,
.section-heading,
.hero-banner h1 {
    color: #102B46 !important;
}

/* Main page paragraphs */
.stApp .main p,
.stApp [data-testid="stChatMessage"] p {
    color: #243B53 !important;
}

/* Chat message text */
div[data-testid="stChatMessage"] {
    background-color: #FFFFFF !important;
    border: 1px solid #DCE5F0 !important;
}

/* Chat input text */
.stChatInput textarea {
    color: #102B46 !important;
    -webkit-text-fill-color: #102B46 !important;
}

/* Sidebar radio button labels remain readable */
section[data-testid="stSidebar"] div[role="radiogroup"] label * {
    color: #FFFFFF !important;
}


/* Main application background and default text */
.stApp {
    background-color: #F3F6FB;
    color: #243B53;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

/* Sidebar background and text */
section[data-testid="stSidebar"] {
    background-color: #102B46;
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

section[data-testid="stSidebar"] .stRadio label {
    color: #FFFFFF !important;
}

/* Main page headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stApp h5 {
    color: #102B46 !important;
    font-weight: 700;
}

/* Main page body text */
.stApp [data-testid="stMarkdownContainer"] p,
.stApp [data-testid="stMarkdownContainer"] li,
.stApp [data-testid="stMarkdownContainer"] span,
.stApp .stCaption,
.stApp label {
    color: #243B53;
}

/* Main title and subtitle */
.main-title {
    color: #102B46 !important;
    font-size: 34px;
    font-weight: 750;
    margin-bottom: 8px;
}

.subtitle {
    color: #52677D !important;
    font-size: 16px;
    margin-bottom: 20px;
}

.section-heading {
    color: #102B46 !important;
    font-size: 24px;
    font-weight: 700;
    margin: 18px 0 8px;
}

/* Home page welcome banner */
.hero-banner {
    background: linear-gradient(120deg, #102B46, #1E5A91);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 28px;
}

.hero-banner h1 {
    color: #FFFFFF !important;
    font-size: 30px;
    margin-bottom: 10px;
}

.hero-banner p {
    color: #E4EEF8 !important;
    font-size: 16px;
    margin-bottom: 0;
}

/* Quick question buttons */
div.stButton > button {
    background-color: #FFFFFF;
    color: #102B46 !important;
    border: 1px solid #D5E0ED;
    border-radius: 12px;
    min-height: 65px;
    font-weight: 600;
    transition: all 0.2s ease;
}

div.stButton > button p {
    color: #102B46 !important;
}

div.stButton > button:hover {
    background-color: #EAF3FF;
    border-color: #2474C6;
    color: #1762A5 !important;
}

/* Chat input */
.stChatInput textarea {
    color: #243B53 !important;
    background-color: #FFFFFF !important;
}

.stChatInput textarea::placeholder {
    color: #71849A !important;
}

/* Chat bubbles */
div[data-testid="stChatMessage"] {
    background-color: #FFFFFF;
    border: 1px solid #E0E8F1;
    border-radius: 14px;
    padding: 14px;
    margin-bottom: 12px;
}

div[data-testid="stChatMessage"] p,
div[data-testid="stChatMessage"] li,
div[data-testid="stChatMessage"] span {
    color: #243B53 !important;
}

/* Expanders */
div[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5F0;
    border-radius: 10px;
}

div[data-testid="stExpander"] p,
div[data-testid="stExpander"] span,
div[data-testid="stExpander"] summary {
    color: #243B53 !important;
}

/* Info and alert boxes */
div[data-testid="stAlert"] p,
div[data-testid="stAlert"] span {
    color: #243B53 !important;
}

/* Dividers */
hr {
    border-color: #DCE5F0;
}

/* Sidebar clear-chat button */
section[data-testid="stSidebar"] div.stButton > button {
    background-color: #FFFFFF;
    color: #102B46 !important;
    border-radius: 10px;
}

section[data-testid="stSidebar"] div.stButton > button p {
    color: #102B46 !important;
}

/* Smooth appearance */
.stApp {
    transition: all 0.2s ease;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------
# 4. SESSION STATE
# --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "Hello! 👋 Welcome to P.E.S. Modern College of Engineering. "
                "I'm your AI college assistant. Ask me about courses, "
                "fees, admissions and college information."
            )
        }
    ]

if "page" not in st.session_state:
    st.session_state.page = "Home"

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# --------------------------------
# 5. HELPER FUNCTIONS
# --------------------------------

def select_quick_question(question):
    st.session_state.pending_question = question
    st.session_state.page = "Chat"


def ask_chatbot(question):

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    result = get_response(question)

    answer = result["answer"]
    source = result["source"]
    score = result["score"]

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "source": source,
        "score": score
    })


# --------------------------------
# 6. SIDEBAR
# --------------------------------

with st.sidebar:

    st.markdown(
        """
        <div style="text-align:center; padding:15px 0 8px;">
            <div style="font-size:48px;">🎓</div>
            <h2 style="color:white; margin-bottom:2px;">
                P.E.S. MODERN
            </h2>
            <p style="color:#BBD0E3; font-size:13px;">
                COLLEGE ENQUIRY ASSISTANT
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### 🧭 NAVIGATION")

    page = st.radio(
    "Choose a page",
    ["Home", "Chat", "About"],
    key="page",
    label_visibility="collapsed"
)

    st.divider()

    st.markdown("### 💬 CHAT SETTINGS")

    if st.button(
        "🗑️ Clear conversation",
        use_container_width=True
    ):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Hello! 👋 Welcome back. How can I help you?"
            }
        ]
        st.session_state.pending_question = None
        st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(
        """
        <div style="
            background:rgba(255,255,255,0.08);
            border-radius:12px;
            padding:13px;
            text-align:center;
        ">
            <p style="color:#C5D8E8; font-size:12px; margin:0;">
                AI POWERED ASSISTANT
            </p>
            <p style="color:white; font-size:13px; margin:5px 0 0;">
                Python • Streamlit • NLP
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------
# 7. PROCESS QUICK QUESTIONS
# --------------------------------

if st.session_state.pending_question:

    question = st.session_state.pending_question

    st.session_state.pending_question = None

    ask_chatbot(question)

    page = "Chat"

# --------------------------------
# 8. HOME PAGE
# --------------------------------

if page == "Home":

    # Welcome banner
    st.markdown(
        """
        <div class="hero-banner">
            <h1>Welcome to P.E.S. Modern College 🎓</h1>
            <p>
                Your smart college assistant is here to help.
                Explore courses, admission details, fee structures
                and other college information.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-heading">Explore College Information</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Select a category to get started.</div>',
        unsafe_allow_html=True
    )

    # Quick question cards
    col1, col2 = st.columns(2, gap="large")

    with col1:

        st.button(
            "📚  Available Courses",
            use_container_width=True,
            on_click=select_quick_question,
            args=("What courses are available in the college?",)
        )

        st.button(
            "💰  MCA Fee Structure",
            use_container_width=True,
            on_click=select_quick_question,
            args=("What is the MCA fee structure?",)
        )

    with col2:

        st.button(
            "📝  Admission Enquiry",
            use_container_width=True,
            on_click=select_quick_question,
            args=("Tell me about the admission process.",)
        )

        st.button(
            "📍  College Location",
            use_container_width=True,
            on_click=select_quick_question,
            args=("Where is P.E.S. Modern College located?",)
        )

    st.write("")

    st.divider()

    st.markdown(
        '<div class="section-heading">Need more information?</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <p style="color:#64748B; font-size:15px;">
            Visit the Chat Assistant from the sidebar and type
            your own question. I'll try to find the most relevant
            information from the available college datasets.
        </p>
        """,
        unsafe_allow_html=True
    )


# --------------------------------
# 9. CHAT PAGE
# --------------------------------

elif page == "Chat":

    st.markdown(
        '<div class="main-title">College Chat Assistant 💬</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Ask questions and get information from college datasets.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    # Display chat history
    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.write(message["content"])

            if (
                message["role"] == "assistant"
                and "source" in message
            ):

                with st.expander("📄 View answer source"):

                    st.write("**Source:**", message["source"])

                    st.write(
                        "**Similarity score:**",
                        message["score"]
                    )

    # Chat input
    question = st.chat_input(
        "Ask about courses, fees, admission or college..."
    )

    if question:

        ask_chatbot(question)

        st.rerun()


# --------------------------------
# 10. ABOUT PAGE
# --------------------------------

elif page == "About":

    st.markdown(
        '<div class="main-title">About This Project 🎓</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'An AI-powered college enquiry assistant.'
        '</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("### 📖 Project Overview")

    st.write(
        """
        The P.E.S. Modern College Enquiry Chatbot is designed to
        provide quick answers to college-related questions.

        It uses Natural Language Processing techniques to identify
        relevant questions from the available datasets and return
        matching information.
        """
    )

    st.markdown("### ⚙️ Technologies Used")

    tech1, tech2, tech3 = st.columns(3)

    with tech1:
        st.markdown("**🐍 Python**")
        st.caption("Programming language")

    with tech2:
        st.markdown("**🌐 Streamlit**")
        st.caption("Web interface")

    with tech3:
        st.markdown("**🧠 NLP**")
        st.caption("Question matching")

    st.divider()

    st.markdown("### ✨ Main Features")

    st.markdown("""
    - Interactive chatbot interface
    - College enquiry categories
    - Course and fee information
    - Admission-related information
    - Dataset-based responses
    - Answer source and similarity score
    """)

    st.divider()

    st.markdown("### 🏛️ College Information")

    st.markdown("**P.E.S. Modern College of Engineering**")

    st.caption("Pune, Maharashtra")
