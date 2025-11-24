from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader

def load_document(filepath: str):
    if filepath.endswith(".pdf"):
        return PyPDFLoader(filepath).load()
    elif filepath.endswith(".docx"):
        return Docx2txtLoader(filepath).load()
    else:
        return TextLoader(filepath).load()
