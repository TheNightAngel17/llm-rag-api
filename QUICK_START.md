# Quick Start Guide

Get your RAG-powered AI assistant running in 5 minutes!

## Prerequisites

- Docker & Docker Compose installed
- Python 3.8+ installed
- OpenAI API key (or Anthropic API key)

## Step-by-Step Setup

### 1. Get the Code

```bash
git clone https://github.com/TheNightAngel17/llm-rag-api.git
cd llm-rag-api
```

### 2. Configure API Keys

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your API key
# For OpenAI:
OPENAI_API_KEY=sk-your-key-here

# For Anthropic (optional):
ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Using Make (recommended):**
```bash
make setup
# Then edit .env to add your API keys
```

### 3. Start Services

```bash
docker-compose up -d
```

**Or with Make:**
```bash
make start
```

Wait 30-60 seconds for services to fully initialize.

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

**Or with Make:**
```bash
make install
```

### 5. Add Documents (Optional)

```bash
# Place your documents in local_data/
mkdir -p local_data
cp /path/to/your/docs/* local_data/
```

### 6. Ingest Documents

```bash
python examples/ingest_documents.py
```

**Or with Make:**
```bash
make ingest
```

If you don't have documents yet, the script will create a sample document for you.

### 7. Try It Out!

```bash
# Basic example
python examples/basic_openai_example.py

# RAG example
python examples/rag_context_example.py
```

**Or with Make:**
```bash
make example-basic
make example-rag
```

## What's Next?

### Use in Your Code

```python
from openai import OpenAI

# Just change the base_url - everything else is the same!
client = OpenAI(
    base_url="http://localhost:8001/v1",
    api_key="not-needed"
)

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "Your question here"}
    ]
)

print(response.choices[0].message.content)
```

### Add More Documents

1. Drop files into `local_data/`
2. Run `python examples/ingest_documents.py` (or `make ingest`)
3. Ask questions - the AI will use your documents!

### Switch LLM Backend

Edit `.env`:

```env
# For OpenAI
LLM_MODE=openai
OPENAI_API_KEY=your-key

# For Anthropic/Claude
LLM_MODE=anthropic
ANTHROPIC_API_KEY=your-key
```

Then restart:
```bash
docker-compose restart
# Or: make restart
```

## Helpful Commands

```bash
# View logs
docker-compose logs -f privategpt
# Or: make logs

# Check status
docker-compose ps
# Or: make status

# Stop services
docker-compose down
# Or: make stop

# Restart services
docker-compose restart
# Or: make restart

# Clean everything (removes data!)
docker-compose down -v
# Or: make clean
```

## Supported File Types

- Text files: `.txt`, `.md`
- Documents: `.pdf`, `.docx`, `.doc`
- Data: `.csv`, `.json`

## Troubleshooting

**Services won't start:**
- Check Docker is running: `docker --version`
- Check logs: `docker-compose logs`

**Connection refused:**
- Wait longer - services take 30-60s to start
- Check status: `docker-compose ps`

**No RAG context in responses:**
- Make sure you ran the ingestion script
- Check documents are in `local_data/`
- Verify ingestion succeeded

**Python import errors:**
- Install requirements: `pip install -r requirements.txt`
- Use a virtual environment

## Architecture

```
Your App (OpenAI SDK)
        ↓
  http://localhost:8001
        ↓
    PrivateGPT (RAG Proxy)
        ↓
    ┌───┴────┐
    ↓        ↓
Qdrant   OpenAI/Anthropic
(Vectors) (LLM Backend)
```

**How it works:**
1. Your app sends a query to PrivateGPT (port 8001)
2. PrivateGPT searches Qdrant for relevant document chunks
3. Relevant context is added to your prompt
4. Request goes to OpenAI/Anthropic with enhanced context
5. Response comes back to your app

**Zero code changes needed** - it's all transparent!

## Learn More

- [Full README](README.md) - Complete documentation
- [Examples README](examples/README.md) - Example details
- [PrivateGPT Docs](https://docs.privategpt.dev/) - PrivateGPT documentation

## Need Help?

- Check the [Troubleshooting](#troubleshooting) section
- Review the logs: `docker-compose logs`
- Open an issue on GitHub

---

**You're all set! Happy building! 🚀**
