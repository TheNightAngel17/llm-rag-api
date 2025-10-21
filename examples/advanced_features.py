"""
Advanced features example showing additional capabilities of the RAG proxy.
"""

from openai import OpenAI

# Point to your local PrivateGPT instance
client = OpenAI(
    base_url="http://localhost:8001/v1",
    api_key="not-needed"
)

def multi_turn_conversation():
    """Example of a multi-turn conversation with context."""
    print("=" * 60)
    print("Multi-Turn Conversation Example")
    print("=" * 60)
    
    # Maintain conversation history
    messages = [
        {"role": "system", "content": "You are a helpful assistant with access to company documents."}
    ]
    
    questions = [
        "What products does the company offer?",
        "What are the pricing plans?",
        "Can you compare the starter and professional plans?"
    ]
    
    for i, question in enumerate(questions, 1):
        print(f"\n{i}. User: {question}")
        
        # Add user message to conversation
        messages.append({"role": "user", "content": question})
        
        # Get response
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages,
            max_tokens=200
        )
        
        assistant_message = response.choices[0].message.content
        print(f"   Assistant: {assistant_message}")
        
        # Add assistant response to conversation history
        messages.append({"role": "assistant", "content": assistant_message})
    
    print()

def temperature_comparison():
    """Compare responses with different temperature settings."""
    print("=" * 60)
    print("Temperature Settings Example")
    print("=" * 60)
    
    question = "What are the key features?"
    temperatures = [0.0, 0.5, 1.0]
    
    print(f"\nQuestion: {question}\n")
    
    for temp in temperatures:
        print(f"Temperature {temp}:")
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": question}],
            temperature=temp,
            max_tokens=100
        )
        
        print(f"  {response.choices[0].message.content[:150]}...")
        print()

def system_prompt_customization():
    """Example showing different system prompts."""
    print("=" * 60)
    print("System Prompt Customization Example")
    print("=" * 60)
    
    question = "Tell me about the product."
    
    system_prompts = [
        "You are a technical expert. Provide detailed technical information.",
        "You are a sales representative. Highlight benefits and value.",
        "You are a customer support agent. Focus on helping customers use the product."
    ]
    
    print(f"\nQuestion: {question}\n")
    
    for i, system_prompt in enumerate(system_prompts, 1):
        print(f"{i}. System Prompt: {system_prompt[:50]}...")
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": question}
            ],
            max_tokens=150
        )
        
        print(f"   Response: {response.choices[0].message.content[:200]}...")
        print()

def token_usage_tracking():
    """Example showing how to track token usage."""
    print("=" * 60)
    print("Token Usage Tracking Example")
    print("=" * 60)
    
    questions = [
        "What is the product?",
        "What are the key features?",
        "How much does it cost?"
    ]
    
    total_tokens = 0
    
    print("\nTracking token usage across multiple queries:\n")
    
    for i, question in enumerate(questions, 1):
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": question}],
            max_tokens=100
        )
        
        usage = response.usage
        total_tokens += usage.total_tokens
        
        print(f"{i}. Question: {question}")
        print(f"   Tokens: {usage.prompt_tokens} (prompt) + "
              f"{usage.completion_tokens} (completion) = "
              f"{usage.total_tokens} (total)")
    
    print(f"\nTotal tokens used: {total_tokens}")
    print()

def error_handling_example():
    """Example showing proper error handling."""
    print("=" * 60)
    print("Error Handling Example")
    print("=" * 60)
    
    print("\nDemonstrating proper error handling:\n")
    
    try:
        # Attempt a request
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Hello!"}],
            max_tokens=50
        )
        print("✓ Request successful!")
        print(f"  Response: {response.choices[0].message.content}")
        
    except Exception as e:
        print(f"✗ Error occurred: {type(e).__name__}")
        print(f"  Message: {str(e)}")
        print("\nTroubleshooting tips:")
        print("- Check if PrivateGPT is running: docker-compose ps")
        print("- Verify the service is healthy: curl http://localhost:8001/health")
        print("- Check logs: docker-compose logs privategpt")
    
    print()

def main():
    """Run all advanced examples."""
    print("\n" + "=" * 60)
    print("PrivateGPT RAG Proxy - Advanced Features")
    print("=" * 60 + "\n")
    
    try:
        # Run examples
        multi_turn_conversation()
        print("\n" + "-" * 60 + "\n")
        
        temperature_comparison()
        print("\n" + "-" * 60 + "\n")
        
        system_prompt_customization()
        print("\n" + "-" * 60 + "\n")
        
        token_usage_tracking()
        print("\n" + "-" * 60 + "\n")
        
        error_handling_example()
        
        print("=" * 60)
        print("Advanced examples completed!")
        print("=" * 60 + "\n")
        
    except Exception as e:
        print(f"\nError: {e}")
        print("\nMake sure:")
        print("1. PrivateGPT is running: docker-compose up -d")
        print("2. Services are ready: docker-compose ps")
        print("3. Documents are ingested: python examples/ingest_documents.py")

if __name__ == "__main__":
    main()
