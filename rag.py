from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv

load_dotenv()

PROMPT = ChatPromptTemplate.from_template(
    """Answer using ONLY the context.
    If the answer is not in the context, say "I could not find that."
    Context:
    {context}
    Question: {question}"""
)

def build_ask(pdf_path="nimbus_handbook.pdf"):
    pages = PyPDFLoader("nimbus_handbook.pdf").load()
    chunks = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    ).split_documents(pages)
    store = FAISS.from_documents(chunks, OpenAIEmbeddings(model="text-embedding-3-small"))
    retriever = store.as_retriever(search_kwargs={'k': 4})
    chain = PROMPT | ChatOpenAI(model="gpt-4o-mini",temperature=0) | StrOutputParser()

    def ask(question):
        docs = retriever.invoke(question)
        context = "\n\n".join(d.page_content for d in docs)
        answer = chain.invoke({"context":context,"question":question})
        return answer, sorted({d.metadata["page"] + 1 for d in docs})

    return ask