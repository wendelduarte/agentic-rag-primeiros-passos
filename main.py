from answer import process_query
from vector_db import setup_vector_db, get_local_content


def main():
    # Setup
    pdf_path = "genai-principles.pdf"

    # Initialize vector database
    print("Setting up vector database...")
    vector_db = setup_vector_db(pdf_path)

    # Get initial context from PDF for routing
    local_context = get_local_content(vector_db, "genai-principles.pdf")

    # Example usage
    query = "What is Agentic RAG?"
    result = process_query(query, vector_db, local_context)
    print("\nFinal Answer:")
    print(result)


if __name__ == "__main__":
    main()