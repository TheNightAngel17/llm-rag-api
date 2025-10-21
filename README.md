# LLM RAG API

A self-hosted RAG (Retrieval-Augmented Generation) proxy using PrivateGPT with OpenAI-compatible API. This setup allows you to use your existing OpenAI SDK code without modification while automatically adding context retrieval from your own documents.

## 🚀 Features

- **OpenAI-Compatible API**: Use the standard OpenAI SDK - no code changes needed
- **Transparent RAG**: Context retrieval happens automatically
- **Multiple LLM Backends**: Support for OpenAI and Anthropic (Claude)
- **Vector Search**: Qdrant vector database for efficient document retrieval
- **Easy Document Ingestion**: Simple scripts to add your documents
- **Docker-Based**: Complete setup with Docker Compose
- **Self-Hosted**: Keep your data private and secure

## 📋 Prerequisites

- Docker and Docker Compose
- Python 3.8+ (for running examples)
- OpenAI API key or Anthropic API key

## 🏃 Quick Start

### 1. Clone and Setup

```bash
git clone https://github.com/TheNightAngel17/llm-rag-api.git
cd llm-rag-api
```

### 2. Configure Environment

Copy the example environment file and add your API keys:

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```env
OPENAI_API_KEY=your-openai-api-key-here
ANTHROPIC_API_KEY=your-anthropic-api-key-here  # Optional
```

### 3. Start Services

```bash
docker-compose up -d
```

This will start:
- **PrivateGPT** on port 8001 (OpenAI-compatible API)
- **Qdrant** on port 6333 (vector database)

Check service status:

```bash
docker-compose ps
```

### 4. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 5. Add Your Documents

Place your documents in the `local_data` directory:

```bash
mkdir -p local_data
cp /path/to/your/documents/* local_data/
```

Supported formats: `.txt`, `.md`, `.pdf`, `.docx`, `.doc`, `.csv`, `.json`

### 6. Ingest Documents

Run the ingestion script to process and index your documents:

```bash
python examples/ingest_documents.py
```

This will:
- Check if PrivateGPT is running
- Process all documents in `local_data/`
- Create embeddings and store them in Qdrant
- Make documents available for RAG queries

### 7. Run Examples

Try the basic OpenAI SDK example:

```bash
python examples/basic_openai_example.py
```

Try the RAG context example:

```bash
python examples/rag_context_example.py
```

## 💡 Usage

### Using with OpenAI SDK

Your existing OpenAI code works without changes - just point it to `localhost:8001`:

```python
from openai import OpenAI

# Point to your local PrivateGPT instance
client = OpenAI(
    base_url="http://localhost:8001/v1",
    api_key="not-needed"  # Local instance doesn't need API key
)

# Use exactly as you would with OpenAI
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "What are our product features?"}
    ]
)

print(response.choices[0].message.content)
```

### How RAG Works Automatically

1. **Without Documents**: Standard LLM responses (no context)
2. **After Ingestion**: PrivateGPT automatically:
   - Searches for relevant document chunks
   - Adds them as context to your prompt
   - Returns context-aware responses

**The same code works in both cases** - RAG is transparent!

### Streaming Responses

```python
stream = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[{"role": "user", "content": "Tell me about..."}],
    stream=True
)

for chunk in stream:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="")
```

## 📁 Directory Structure

```
llm-rag-api/
├── docker-compose.yml       # Docker services configuration
├── settings.yaml           # PrivateGPT configuration
├── .env.example           # Environment variables template
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── examples/             # Example scripts
│   ├── basic_openai_example.py
│   ├── rag_context_example.py
│   └── ingest_documents.py
├── local_data/           # Your documents go here
└── qdrant_storage/       # Qdrant vector database storage
```

## 🔧 Configuration

### Switching LLM Backends

Edit `.env` to change the LLM backend:

**For OpenAI:**
```env
LLM_MODE=openai
OPENAI_API_KEY=your-key
```

**For Anthropic (Claude):**
```env
LLM_MODE=anthropic
ANTHROPIC_API_KEY=your-key
```

### Adjusting Settings

Edit `settings.yaml` to customize:
- Model selection
- Context window size
- Embedding model
- Qdrant configuration
- CORS settings

## 🎯 Use Cases

1. **Customer Support**: Answer questions using your product documentation
2. **Internal Knowledge Base**: Query company documents and policies
3. **Research Assistant**: Search through research papers and notes
4. **Code Documentation**: Query your codebase documentation
5. **Legal/Compliance**: Search through contracts and regulations

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Your Application                        │
│                   (OpenAI SDK Client)                       │
└────────────────────────┬────────────────────────────────────┘
                         │
                         │ HTTP (localhost:8001/v1)
                         │
┌────────────────────────▼────────────────────────────────────┐
│                    PrivateGPT Proxy                         │
│                  (RAG Orchestration)                        │
│                                                             │
│  ┌─────────────┐      ┌──────────────┐                    │
│  │   Context   │◄────►│   Document   │                    │
│  │  Retrieval  │      │  Processing  │                    │
│  └─────────────┘      └──────────────┘                    │
└──────────┬──────────────────────────────┬──────────────────┘
           │                              │
           │                              │
           ▼                              ▼
    ┌─────────────┐              ┌─────────────────┐
    │   Qdrant    │              │  LLM Backend    │
    │ (Vectors)   │              │ (OpenAI/Claude) │
    │ Port: 6333  │              │                 │
    └─────────────┘              └─────────────────┘
```

**Data Flow:**
1. Your app sends a query using OpenAI SDK to PrivateGPT (port 8001)
2. PrivateGPT searches Qdrant for relevant document chunks
3. Retrieved context is injected into the prompt
4. Enhanced prompt is sent to the LLM backend (OpenAI/Anthropic)
5. LLM generates context-aware response
6. Response flows back to your application

**Zero code changes needed** - RAG happens transparently!

## 🛠️ Advanced Usage

### Utility Scripts

- **validate_setup.py**: Validates that all files and configurations are correct
- **health_check.py**: Checks if services are running and healthy
- Use with `--wait` flag to wait for services to start

```bash
# Validate your setup
python validate_setup.py

# Check service health
python health_check.py

# Wait for services to be ready
python health_check.py --wait
```

### API Endpoints

- **Chat Completions**: `POST /v1/chat/completions` (OpenAI-compatible)
- **Ingest Documents**: `POST /v1/ingest`
- **Health Check**: `GET /health`
- **Web UI**: `http://localhost:8001` (if enabled)

### Adding More Documents

1. Add files to `local_data/`
2. Run `python examples/ingest_documents.py`
3. Documents are immediately available for queries

### Using Make Commands

This project includes a Makefile for convenience:

```bash
# Show all available commands
make help

# Complete setup
make setup

# Validate configuration
make validate

# Start services and check health
make start
make health

# Ingest documents
make ingest

# Run examples
make example-basic
make example-rag
make example-advanced

# View logs
make logs
```

### Viewing Logs

```bash
# View PrivateGPT logs
docker-compose logs -f privategpt

# View Qdrant logs
docker-compose logs -f qdrant

# Or use make
make logs
```

### Stopping Services

```bash
docker-compose down
```

To also remove volumes (will delete ingested documents):

```bash
docker-compose down -v
```

## 🔒 Security Considerations

- Keep your API keys secure in `.env` (never commit to git)
- The `.env` file is in `.gitignore` by default
- PrivateGPT runs locally - your documents stay private
- Use firewall rules if exposing services beyond localhost

## 🐛 Troubleshooting

### Services Won't Start

```bash
# Check Docker is running
docker --version

# Check logs
docker-compose logs
```

### Ingestion Fails

```bash
# Ensure PrivateGPT is ready
curl http://localhost:8001/health

# Check document format is supported
```

### Connection Refused

```bash
# Wait for services to fully start (can take 30-60 seconds)
docker-compose ps

# Restart if needed
docker-compose restart
```

## 📚 Resources

- [PrivateGPT Documentation](https://docs.privategpt.dev/)
- [OpenAI SDK Documentation](https://platform.openai.com/docs/api-reference)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source. Please check individual component licenses:
- PrivateGPT: Apache 2.0
- Qdrant: Apache 2.0
- OpenAI SDK: MIT

## 💬 Support

For issues and questions:
- Open an issue on GitHub
- Check the troubleshooting section above
- Review PrivateGPT documentation

---

**Built with ❤️ using PrivateGPT, Qdrant, and OpenAI SDK**
