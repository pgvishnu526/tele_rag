from rag.embeddings.embedding import get_embedding_model

def main():
    embed_model = get_embedding_model()

    text = "This is a simple test sentence for embeddings."
    vector = embed_model.get_text_embedding(text)

    print("Embedding length:", len(vector))
    print("First 5 values:", vector[:5])
    print("Embedding working successfully!")

if __name__ == "__main__":
    main()
