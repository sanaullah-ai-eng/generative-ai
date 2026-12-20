from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate ,ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
import streamlit as st

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

st.header('Research Tools')

paper_input = st.selectbox(
    "Select Research Paper Name",
    [
        "Attention Is All You Need",
        "BERT: Pre-training of Deep Bidirectional Transformers",
        "GPT-3: Language Models are Few-Shot Learners",
        "Diffusion Models Beat GANs on Image Synthesis",
    ],
)

style_input = st.selectbox(
    "Select Explanation Style",
    ["Beginner-Friendly", "Technical", "Code-Oriented", "Mathematical"],
)

length_input = st.selectbox(
    "Select Explanation Length",
    [
        "Short (1-2 paragraphs)",
        "Medium (3-5 paragraphs)",
        "Long (detailed explanation)",
    ],
)

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are an AI research assistant. Explain research papers clearly using Markdown "
            "and valid LaTeX for equations when helpful.",
        ),
        (
            "human",
            "Research Paper: {paper}\n"
            "Explanation Style: {style}\n"
            "Length: {length}\n\n"
            "Provide the explanation now. If Mathematical style or Long length is selected, "
            "include key formulas and 2-3 mathematical/conceptual questions at the end.",
        ),
    ]
)
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
chain = prompt | model | StrOutputParser()

if st.button("Summarize"):
    with st.spinner("Generating summary..."):
        raw_output = chain.invoke(
            {
                "paper": paper_input,
                "style": style_input,
                "length": length_input,
            }
        )
    st.markdown(raw_output)