"""
Basic example showing how to use the PrivateGPT RAG proxy with the standard OpenAI SDK.
This demonstrates that your existing OpenAI code works without modification.
"""

from openai import OpenAI

# Point to your local PrivateGPT instance instead of OpenAI's API
client = OpenAI(
    base_url="http://localhost:8001/v1",
    api_key="not-needed"  # PrivateGPT doesn't require an API key for local access
)

def basic_chat_example():
    """Simple chat completion example."""
    print("=" * 60)
    print("Basic Chat Example (without RAG context)")
    print("=" * 60)
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",  # Model name passed through to backend
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What is the capital of France?"}
        ],
        max_tokens=150
    )
    
    print(f"\nQuestion: What is the capital of France?")
    print(f"Answer: {response.choices[0].message.content}")
    print(f"\nTokens used: {response.usage.total_tokens}")
    print()

def streaming_example():
    """Example with streaming responses."""
    print("=" * 60)
    print("Streaming Example")
    print("=" * 60)
    
    print("\nQuestion: Tell me a short story about AI.")
    print("Answer: ", end="", flush=True)
    
    stream = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "user", "content": "Tell me a short story about AI in 2 sentences."}
        ],
        stream=True
    )
    
    for chunk in stream:
        if chunk.choices[0].delta.content is not None:
            print(chunk.choices[0].delta.content, end="", flush=True)
    
    print("\n")

def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("PrivateGPT RAG Proxy - Basic OpenAI SDK Examples")
    print("=" * 60 + "\n")
    
    try:
        basic_chat_example()
        streaming_example()
        
        print("=" * 60)
        print("Examples completed successfully!")
        print("=" * 60)
    except Exception as e:
        print(f"\nError: {e}")
        print("\nMake sure PrivateGPT is running at http://localhost:8001")
        print("Start it with: docker-compose up -d")

if __name__ == "__main__":
    main()
