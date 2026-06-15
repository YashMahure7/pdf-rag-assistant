from langchain_community.vectorstores import FAISS
def create_vector_store(chunks, embeddings):

    vectorstore = FAISS.from_texts(
        texts=chunks,
        embedding=embeddings
    )

    vectorstore.save_local("vectorstore/faiss_index")

    return vectorstore