"""
Example demonstrating transparent RAG with context retrieval.
The same OpenAI SDK code works with or without RAG - the proxy handles it automatically.
"""

from openai import OpenAI

# Point to your local PrivateGPT instance
client = OpenAI(
    base_url="http://localhost:8001/v1",
    api_key="not-needed"
)

def query_without_context():
    """Query without any document context (standard LLM response)."""
    print("=" * 60)
    print("Query WITHOUT Context (Standard LLM)")
    print("=" * 60)
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "What are the key features of our product?"}
        ],
        max_tokens=200
    )
    
    print(f"\nQuestion: What are the key features of our product?")
    print(f"Answer: {response.choices[0].message.content}")
    print("\nNote: Without ingested documents, the LLM cannot provide specific information.")
    print()

def query_with_context():
    """
    Query with document context (RAG-enhanced response).
    
    Note: This requires documents to be ingested first using the ingestion script.
    After ingestion, PrivateGPT automatically retrieves relevant context.
    """
    print("=" * 60)
    print("Query WITH Context (RAG-Enhanced)")
    print("=" * 60)
    
    # Same code structure, but PrivateGPT will automatically:
    # 1. Retrieve relevant document chunks from Qdrant
    # 2. Add them as context to the LLM prompt
    # 3. Generate a context-aware response
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "What are the key features of our product?"}
        ],
        max_tokens=200,
        # You can optionally add metadata to control RAG behavior
        # temperature=0.7,
    )
    
    print(f"\nQuestion: What are the key features of our product?")
    print(f"Answer: {response.choices[0].message.content}")
    print("\nNote: With ingested documents, the LLM provides specific information from your data.")
    print()

def comparison_example():
    """Compare responses with and without RAG context."""
    print("\n" + "=" * 60)
    print("Transparent RAG Comparison")
    print("=" * 60)
    print("\nThe same OpenAI SDK code produces different results based on")
    print("whether documents are ingested - RAG happens automatically!\n")
    
    query_without_context()
    
    print("\n" + "-" * 60)
    print("After running the ingestion script (ingest_documents.py):")
    print("-" * 60 + "\n")
    
    query_with_context()

def contextual_qa_example():
    """Example showing contextual Q&A about ingested documents."""
    print("=" * 60)
    print("Contextual Q&A Example")
    print("=" * 60)
    
    questions = [
        "What is the main topic of the documents?",
        "Can you summarize the key points?",
        "Are there any specific examples mentioned?",
    ]
    
    print("\nAsking multiple questions about ingested documents:\n")
    
    for i, question in enumerate(questions, 1):
        print(f"\n{i}. Question: {question}")
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant. Answer based on the provided context."},
                {"role": "user", "content": question}
            ],
            max_tokens=150
        )
        
        print(f"   Answer: {response.choices[0].message.content[:200]}...")
    
    print()

def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("PrivateGPT RAG Proxy - Transparent RAG Examples")
    print("=" * 60 + "\n")
    
    print("These examples demonstrate how RAG works transparently.")
    print("Your existing OpenAI code doesn't need to change!\n")
    
    try:
        comparison_example()
        
        print("\n" + "=" * 60)
        print("To see RAG in action:")
        print("=" * 60)
        print("1. Place documents in ./local_data/")
        print("2. Run: python examples/ingest_documents.py")
        print("3. Re-run this script to see context-aware responses")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\nError: {e}")
        print("\nMake sure PrivateGPT is running at http://localhost:8001")
        print("Start it with: docker-compose up -d")

if __name__ == "__main__":
    main()
