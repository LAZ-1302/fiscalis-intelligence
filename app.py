
import streamlit as st
import json
import uuid
from pathlib import Path
from datetime import datetime
from core.rag import generate_answer


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Fiscalis Intelligence",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# CONVERSATION STORAGE
# ==========================================

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

HISTORY_FILE = DATA_DIR / "conversations.json"


def load_conversations():
    if HISTORY_FILE.exists():
        try:
            with open(HISTORY_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)
                return data if isinstance(data, list) else []
        except (json.JSONDecodeError, OSError):
            return []

    return []


def save_conversations():
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            st.session_state.conversations,
            file,
            ensure_ascii=False,
            indent=4
        )


# ==========================================
# SESSION STATE
# ==========================================

if "conversations" not in st.session_state:
    st.session_state.conversations = load_conversations()

if "active_conversation" not in st.session_state:
    st.session_state.active_conversation = (
        st.session_state.conversations[0]["id"]
        if st.session_state.conversations
        else None
    )


def get_active_conversation():
    for conversation in st.session_state.conversations:
        if conversation["id"] == st.session_state.active_conversation:
            return conversation

    return None


def create_conversation():
    conversation = {
        "id": str(uuid.uuid4()),
        "title": "Nouvelle conversation",
        "date": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "messages": []
    }

    st.session_state.conversations.insert(0, conversation)
    st.session_state.active_conversation = conversation["id"]

    save_conversations()


# ==========================================
# CUSTOM CSS
# ==========================================

st.markdown("""
<style>

/* GLOBAL */

:root {
    --navy: #142D4E;
    --blue: #244D78;
    --gold: #C6A45C;
    --text: #172B43;
}

.stApp {
    background: linear-gradient(
        135deg,
        #F4F7FB 0%,
        #EAF0F7 100%
    );
    color: var(--text);
    font-family: "Segoe UI", Arial, sans-serif;
}

.block-container {
    max-width: 1150px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

/* KEEP STREAMLIT HEADER CONTROLS VISIBLE */

#MainMenu,
footer {
    visibility: hidden;
}

header {
    visibility: visible !important;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #142D4E 0%,
        #1B3A5E 100%
    ) !important;
    border-right: 1px solid #29496C;
}

section[data-testid="stSidebar"] > div {
    background: transparent !important;
}

section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #FFFFFF !important;
}

.sidebar-brand {
    font-size: 30px;
    font-weight: 850;
    color: #FFFFFF;
    letter-spacing: -1px;
    margin-bottom: 5px;
}

.sidebar-description {
    font-size: 12px;
    color: #C8D6E6;
    line-height: 1.8;
    margin-bottom: 15px;
}

.sidebar-label {
    color: #D7B56D;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    margin-top: 15px;
    margin-bottom: 12px;
}

section[data-testid="stSidebar"] hr {
    border-color: rgba(255,255,255,0.18);
}

/* SIDEBAR BUTTONS */

section[data-testid="stSidebar"] .stButton > button {
    background: rgba(255,255,255,0.08);
    color: #FFFFFF !important;
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 9px;
    padding: 10px;
    font-size: 13px;
    transition: all 0.25s ease;
}

section[data-testid="stSidebar"] .stButton > button:hover {
    background: #315477;
    border-color: #C6A45C;
}

/* NEW CHAT BUTTON */

section[data-testid="stSidebar"] .new-chat .stButton > button {
    background: #C6A45C;
    color: #142D4E !important;
    font-weight: 750;
    text-align: center;
    border: none;
}

section[data-testid="stSidebar"] .new-chat .stButton > button:hover {
    background: #E0C47F;
}

/* SIDEBAR SELECTBOX */

section[data-testid="stSidebar"] [data-baseweb="select"] {
    background: #244463;
    border-radius: 8px;
}

section[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #FFFFFF !important;
}

/* MAIN HEADER */

.main-title {
    font-size: 39px;
    font-weight: 850;
    color: #142D4E;
    letter-spacing: -1.2px;
    margin-bottom: 8px;
}

.main-subtitle {
    font-size: 15px;
    color: #40536B;
    line-height: 1.8;
}

.header-line {
    height: 4px;
    width: 75px;
    background: linear-gradient(
        90deg,
        #C6A45C,
        #E7D5A6
    );
    border-radius: 10px;
    margin-top: 20px;
    margin-bottom: 32px;
}

/* WELCOME CARD */

.welcome-box {
    background: #FFFFFF;
    border: 1px solid #DCE5EF;
    border-left: 5px solid #C6A45C;
    border-radius: 17px;
    padding: 35px;
    margin-bottom: 30px;
    box-shadow: 0 10px 30px rgba(20,45,78,0.07);
    transition: all 0.3s ease;
}

.welcome-box:hover {
    transform: translateY(-3px);
    box-shadow: 0 15px 35px rgba(20,45,78,0.10);
}

.welcome-heading {
    font-size: 25px;
    font-weight: 800;
    color: #142D4E;
    margin-bottom: 15px;
}

.welcome-description {
    font-size: 15px;
    color: #263B53;
    line-height: 1.9;
}

/* SECTION TITLES */

.section-title {
    font-size: 20px;
    font-weight: 800;
    color: #142D4E;
    margin-top: 25px;
    margin-bottom: 18px;
}

/* QUESTION CARDS */

.question-card {
    background: #FFFFFF;
    border: 1px solid #DCE5EF;
    border-radius: 13px;
    padding: 22px;
    min-height: 120px;
    color: #263B53;
    font-size: 14px;
    line-height: 1.9;
    box-shadow: 0 5px 18px rgba(20,45,78,0.05);
    transition: all 0.3s ease;
}

.question-card:hover {
    border-color: #C6A45C;
    transform: translateY(-4px);
}

/* CHAT MESSAGES */

[data-testid="stChatMessage"] {
    background: #FFFFFF;
    border: 1px solid #DCE5EF;
    border-radius: 14px;
    padding: 18px 22px;
    margin-bottom: 15px;
    box-shadow: 0 4px 15px rgba(20,45,78,0.045);
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li,
[data-testid="stChatMessage"] td,
[data-testid="stChatMessage"] th {
    color: #172B43 !important;
    font-size: 15px;
    line-height: 1.85;
}

[data-testid="stChatMessage"] h1,
[data-testid="stChatMessage"] h2,
[data-testid="stChatMessage"] h3,
[data-testid="stChatMessage"] h4 {
    color: #142D4E !important;
}

/* CHAT TABLES */

[data-testid="stChatMessage"] table {
    width: 100%;
    border-collapse: collapse;
}

[data-testid="stChatMessage"] th {
    background: #E8EEF5;
    font-weight: 750;
}

[data-testid="stChatMessage"] td,
[data-testid="stChatMessage"] th {
    border: 1px solid #D5DFEA;
    padding: 10px;
}

/* CHAT INPUT */

/* CHAT INPUT - WHITE DESIGN */

[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #D5DFEA !important;
    border-radius: 14px !important;
    box-shadow: 0 5px 18px rgba(20,45,78,0.07);
}

[data-testid="stChatInput"] > div {
    background: #FFFFFF !important;
}

[data-testid="stChatInput"] textarea {
    background: #FFFFFF !important;
    color: #172B43 !important;
    -webkit-text-fill-color: #172B43 !important;
    font-size: 15px !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #718096 !important;
    -webkit-text-fill-color: #718096 !important;
}

[data-testid="stChatInput"] button {
    background: #FFFFFF !important;
    color: #142D4E !important;
}
/* EXPANDER */

[data-testid="stExpander"] {
    background: #FFFFFF;
    border: 1px solid #DCE5EF;
    border-radius: 11px;
}

[data-testid="stExpander"] summary {
    color: #142D4E !important;
    font-weight: 700;
}

/* FOOTER */

.custom-footer {
    text-align: center;
    color: #65758A;
    font-size: 12px;
    margin-top: 55px;
    padding: 22px;
    border-top: 1px solid #DCE5EF;
}

/* ANIMATION */

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(10px);
    }

    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.main .block-container {
    animation: fadeIn 0.5s ease-out;
}

/* RESPONSIVE */

@media (max-width: 768px) {
    .main-title {
        font-size: 29px;
    }

    .welcome-box {
        padding: 23px;
    }

    .welcome-heading {
        font-size: 21px;
    }
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
        <div class="sidebar-brand">Fiscalis Intelligence</div>
        <div class="sidebar-description">
            Assistant pédagogique intelligent
            <br>
            Votre espace documentaire académique
        </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown(
        '<div class="sidebar-label">Nouvelle conversation</div>',
        unsafe_allow_html=True
    )

    with st.container():
        st.markdown('<div class="new-chat">', unsafe_allow_html=True)

        if st.button("Nouvelle conversation", use_container_width=True):
            create_conversation()
            st.rerun()

        st.markdown('</div>', unsafe_allow_html=True)

    st.divider()

    st.markdown(
        '<div class="sidebar-label">Historique des conversations</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.conversations:

        st.caption("Aucune conversation pour le moment.")

    else:

        for conv in st.session_state.conversations:

            title = conv.get("title", "Conversation")

            if len(title) > 30:
                title = title[:30] + "..."

            if conv["id"] == st.session_state.active_conversation:
                title = "● " + title

            if st.button(
                title,
                key=f"conversation_{conv['id']}",
                use_container_width=True
            ):
                st.session_state.active_conversation = conv["id"]
                st.rerun()

    st.divider()

    st.markdown(
        '<div class="sidebar-label">Paramètres</div>',
        unsafe_allow_html=True
    )

    language = st.selectbox(
        "Langue de l'interface",
        ["Français", "العربية"]
    )

    st.divider()

    st.markdown("""
        <div style="
            color:#C8D6E6;
            font-size:12px;
            line-height:1.8;
            text-align:center;
            padding-top:12px;
        ">
            Fiscalis Intelligence
            <br>
            Version 1.0
        </div>
    """, unsafe_allow_html=True)


# ==========================================
# ACTIVE CONVERSATION
# ==========================================

conversation = get_active_conversation()


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown("""
    <div class="main-title">Fiscalis Intelligence</div>

    <div class="main-subtitle">
        Votre assistant intelligent pour accéder
        à l'information académique et documentaire.
    </div>

    <div class="header-line"></div>
""", unsafe_allow_html=True)


# ==========================================
# WELCOME SECTION
# ==========================================

if conversation is None or not conversation["messages"]:

    st.markdown(
        """
        <div class="welcome-box">
            <div class="welcome-heading">
                Bienvenue sur Fiscalis Intelligence
            </div>
            <div class="welcome-description">
                Posez vos questions et obtenez des réponses
                claires à partir des documents disponibles.
                <br><br>
                L'assistant analyse les ressources documentaires
                pour retrouver les informations pertinentes,
                formuler une réponse et indiquer les sources utilisées.
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-title">Exemples de questions</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="question-card">
                Quelles sont les obligations comptables
                des commerçants selon la loi 9-88 ?
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            """
            <div class="question-card">
                Quelles sont les principales dispositions
                de la loi 17-95 relative aux sociétés anonymes ?
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================
# DISPLAY CONVERSATION MESSAGES
# ==========================================

if conversation:

    for message in conversation["messages"]:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message.get("sources"):

                with st.expander("Sources consultées"):

                    for source in message["sources"]:

                        st.write(
                            f"{source['document']} — Page {source['page']}"
                        )


# ==========================================
# CHAT INPUT
# ==========================================

question = st.chat_input("Posez votre question ici...")


if question:

    # Create a conversation if none is active

    if conversation is None:

        create_conversation()
        conversation = get_active_conversation()

    # Save user question

    conversation["messages"].append({
        "role": "user",
        "content": question
    })

    # Set conversation title

    if conversation["title"] == "Nouvelle conversation":
        conversation["title"] = question[:45]

    save_conversations()

    # Display user question

    with st.chat_message("user"):
        st.markdown(question)

    # Generate answer

    with st.chat_message("assistant"):

        with st.spinner("Recherche dans les documents..."):

            try:

                result = generate_answer(question)

                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(answer)

                if sources:

                    with st.expander("Sources consultées"):

                        for source in sources:

                            st.write(
                                f"{source['document']} — Page {source['page']}"
                            )

                # Save assistant response

                conversation["messages"].append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

                save_conversations()

            except Exception as e:

                error_message = (
                    f"Une erreur est survenue : {e}"
                )

                st.error(error_message)

                conversation["messages"].append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })

                save_conversations()


# ==========================================
# FOOTER
# ==========================================

st.markdown("""
    <div class="custom-footer">
        Fiscalis Intelligence — Version 1.0
        <br>
        Assistant pédagogique intelligent
    </div>
""", unsafe_allow_html=True)
