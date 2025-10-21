"""
Document ingestion script for PrivateGPT RAG system.

This script ingests documents from the local_data directory into the
Qdrant vector database for RAG (Retrieval-Augmented Generation).

Usage:
    1. Place your documents in ./local_data/
    2. Run: python examples/ingest_documents.py
    3. Documents will be processed and stored in Qdrant
"""

import os
import sys
import requests
import time
from pathlib import Path

# PrivateGPT API endpoint
BASE_URL = "http://localhost:8001"
INGEST_ENDPOINT = f"{BASE_URL}/v1/ingest"
HEALTH_ENDPOINT = f"{BASE_URL}/health"

# Local data directory
LOCAL_DATA_DIR = Path("./local_data")

def check_service_health():
    """Check if PrivateGPT service is running."""
    try:
        response = requests.get(HEALTH_ENDPOINT, timeout=5)
        return response.status_code == 200
    except requests.exceptions.RequestException:
        return False

def wait_for_service(max_attempts=30, delay=2):
    """Wait for PrivateGPT service to become available."""
    print("Checking PrivateGPT service availability...")
    
    for attempt in range(max_attempts):
        if check_service_health():
            print("✓ PrivateGPT service is ready!")
            return True
        
        if attempt < max_attempts - 1:
            print(f"  Waiting for service... (attempt {attempt + 1}/{max_attempts})")
            time.sleep(delay)
    
    return False

def get_documents_to_ingest():
    """Get list of documents from local_data directory."""
    if not LOCAL_DATA_DIR.exists():
        print(f"Error: Directory {LOCAL_DATA_DIR} does not exist.")
        print(f"Creating directory: {LOCAL_DATA_DIR}")
        LOCAL_DATA_DIR.mkdir(parents=True, exist_ok=True)
        return []
    
    # Supported file types
    supported_extensions = {'.txt', '.md', '.pdf', '.docx', '.doc', '.csv', '.json'}
    
    documents = []
    for file_path in LOCAL_DATA_DIR.rglob('*'):
        if file_path.is_file() and file_path.suffix.lower() in supported_extensions:
            documents.append(file_path)
    
    return documents

def ingest_file(file_path):
    """Ingest a single file into PrivateGPT."""
    print(f"\nIngesting: {file_path.name}")
    
    try:
        with open(file_path, 'rb') as f:
            files = {'file': (file_path.name, f)}
            response = requests.post(INGEST_ENDPOINT, files=files, timeout=60)
        
        if response.status_code == 200:
            result = response.json()
            print(f"  ✓ Successfully ingested: {file_path.name}")
            return True
        else:
            print(f"  ✗ Failed to ingest {file_path.name}: {response.status_code}")
            print(f"    Response: {response.text}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"  ✗ Error ingesting {file_path.name}: {e}")
        return False

def create_sample_document():
    """Create a sample document if local_data is empty."""
    sample_file = LOCAL_DATA_DIR / "sample_product_info.txt"
    
    sample_content = """Product Information: SuperWidget Pro

SuperWidget Pro is our flagship product designed for modern businesses.

Key Features:
- Advanced AI-powered automation
- Real-time data synchronization
- 99.9% uptime guarantee
- Enterprise-grade security
- 24/7 customer support
- Seamless integration with popular tools

Pricing:
- Starter Plan: $29/month
- Professional Plan: $99/month
- Enterprise Plan: Custom pricing

Use Cases:
1. Business automation
2. Data analytics
3. Team collaboration
4. Project management

SuperWidget Pro has helped over 10,000 companies improve their productivity by 45% on average.

For more information, visit our website or contact sales@superwidget.com
"""
    
    with open(sample_file, 'w') as f:
        f.write(sample_content)
    
    print(f"Created sample document: {sample_file}")
    return sample_file

def main():
    """Main ingestion workflow."""
    print("=" * 60)
    print("PrivateGPT Document Ingestion")
    print("=" * 60 + "\n")
    
    # Check if service is running
    if not wait_for_service():
        print("\n✗ Error: PrivateGPT service is not available.")
        print("  Please start the service with: docker-compose up -d")
        sys.exit(1)
    
    print()
    
    # Get documents to ingest
    documents = get_documents_to_ingest()
    
    if not documents:
        print(f"No documents found in {LOCAL_DATA_DIR}")
        print("\nCreating a sample document for demonstration...")
        sample_doc = create_sample_document()
        documents = [sample_doc]
        print("\nYou can add your own documents to this directory.")
    
    print(f"\nFound {len(documents)} document(s) to ingest:")
    for doc in documents:
        print(f"  - {doc.name}")
    
    print("\n" + "-" * 60)
    print("Starting ingestion process...")
    print("-" * 60)
    
    # Ingest each document
    successful = 0
    failed = 0
    
    for doc in documents:
        if ingest_file(doc):
            successful += 1
        else:
            failed += 1
    
    # Summary
    print("\n" + "=" * 60)
    print("Ingestion Summary")
    print("=" * 60)
    print(f"Total documents: {len(documents)}")
    print(f"Successfully ingested: {successful}")
    print(f"Failed: {failed}")
    print("=" * 60 + "\n")
    
    if successful > 0:
        print("✓ Documents are now available for RAG queries!")
        print("\nTry running: python examples/rag_context_example.py")
    
    return 0 if failed == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
