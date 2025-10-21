# Examples

This directory contains example scripts demonstrating how to use the PrivateGPT RAG proxy.

## Available Examples

### 1. basic_openai_example.py

Demonstrates basic usage of the OpenAI SDK with PrivateGPT. Shows that your existing OpenAI code works without modification.

**Usage:**
```bash
python examples/basic_openai_example.py
```

**What it shows:**
- Simple chat completions
- Streaming responses
- Standard OpenAI SDK patterns

### 2. rag_context_example.py

Demonstrates transparent RAG (Retrieval-Augmented Generation) with automatic context retrieval.

**Usage:**
```bash
python examples/rag_context_example.py
```

**What it shows:**
- Queries without document context (standard LLM)
- Queries with document context (RAG-enhanced)
- How the same code produces different results based on ingested documents
- Contextual Q&A examples

### 3. ingest_documents.py

Script to ingest documents from the `local_data` directory into the RAG system.

**Usage:**
```bash
python examples/ingest_documents.py
```

**What it does:**
- Checks if PrivateGPT service is running
- Scans `local_data/` for supported document types
- Processes and indexes documents in Qdrant
- Creates a sample document if none exist
- Provides ingestion summary

**Supported formats:** `.txt`, `.md`, `.pdf`, `.docx`, `.doc`, `.csv`, `.json`

### 4. advanced_features.py

Demonstrates advanced features and capabilities of the RAG proxy.

**Usage:**
```bash
python examples/advanced_features.py
```

**What it shows:**
- Multi-turn conversations with context
- Temperature settings comparison
- Custom system prompts
- Token usage tracking
- Error handling best practices

## Getting Started

1. **Start the services:**
   ```bash
   docker-compose up -d
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Add your documents:**
   ```bash
   cp /path/to/your/documents/* local_data/
   ```

4. **Ingest documents:**
   ```bash
   python examples/ingest_documents.py
   ```

5. **Run the examples:**
   ```bash
   python examples/basic_openai_example.py
   python examples/rag_context_example.py
   ```

## Key Concepts

### OpenAI SDK Compatibility

All examples use the standard OpenAI SDK. The only change needed is pointing to your local PrivateGPT instance:

```python
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:8001/v1",
    api_key="not-needed"
)
```

After that, use the SDK exactly as you would with OpenAI's API.

### Transparent RAG

RAG (Retrieval-Augmented Generation) happens automatically:

1. **Before ingestion**: Standard LLM responses
2. **After ingestion**: 
   - PrivateGPT searches your documents
   - Relevant chunks are added as context
   - LLM generates context-aware responses

**Your code doesn't change** - the proxy handles everything!

### Document Ingestion

Documents must be ingested before they can be used for RAG:

1. Place files in `local_data/`
2. Run `ingest_documents.py`
3. Documents are processed and stored in Qdrant
4. Ready for RAG queries immediately

## Customization

You can customize the examples for your use case:

- Change model names (gpt-3.5-turbo, gpt-4, claude-3, etc.)
- Adjust max_tokens, temperature, and other parameters
- Add conversation history for multi-turn conversations
- Implement custom document processing logic

## Troubleshooting

**Error: Connection refused**
- Ensure PrivateGPT is running: `docker-compose ps`
- Wait 30-60 seconds after starting services

**No context in responses**
- Run `ingest_documents.py` first
- Check that documents are in `local_data/`
- Verify ingestion was successful in the script output

**Import errors**
- Install requirements: `pip install -r requirements.txt`
- Use a virtual environment: `python -m venv venv && source venv/bin/activate`
