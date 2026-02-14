import streamlit as st
import os
from dotenv import load_dotenv

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA

# Load environment variables
load_dotenv()

# -------- CONFIG --------
PDF_FOLDER_PATH = r"D:\Balaji\Gen AI\RAG"
# ------------------------

st.set_page_config(page_title="RAG Chatbot", layout="wide")
st.title("📚 RAG Chatbot (Folder Based PDF Loading)")

documents = []

if os.path.exists(PDF_FOLDER_PATH):

    pdf_files = [f for f in os.listdir(PDF_FOLDER_PATH) if f.endswith(".pdf")]

    if pdf_files:

        for file in pdf_files:
            full_path = os.path.join(PDF_FOLDER_PATH, file)
            loader = PyPDFLoader(full_path)
            documents.extend(loader.load())

        st.success(f"Loaded {len(pdf_files)} PDF(s) from folder.")

        # Split documents
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        docs = splitter.split_documents(documents)

        # Create embeddings
        embeddings = OpenAIEmbeddings()

        # Create vector store
        vectorstore = FAISS.from_documents(docs, embeddings)

        # Create LLM
        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0
        )

        # Create RAG chain
        qa_chain = RetrievalQA.from_chain_type(
            llm=llm,
            retriever=vectorstore.as_retriever(),
            return_source_documents=True
        )

        # Ask Question
        user_question = st.text_input("Ask a question from the loaded PDFs")

        if user_question:
            response = qa_chain.invoke({"query": user_question})

            st.write("### 🤖 Answer:")
            st.write(response["result"])

            with st.expander("📄 Source Chunks"):
                for doc in response["source_documents"]:
                    st.write(doc.page_content)

    else:
        st.error("No PDF files found in the folder.")

else:
    st.error("Invalid folder path.")
