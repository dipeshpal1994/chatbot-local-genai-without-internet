# Chatbot: Local GenAI Without Internet

## Install Ollama
brew install ollama
ollama serve
ollama pull llama3.2

## Create virtual environment
python3 -m venv venv
source venv/bin/activate

## Install dependencies
pip install -r requirements.txt

## Start server
uvicorn app:app --reload

Open:
http://127.0.0.1:8000/docs

## Design diagrams

These high-resolution PNG diagrams are designed for repository documentation, presentations and interview walkthroughs.

### System architecture

![Local Offline GenAI Chatbot system architecture](docs/diagrams/system-architecture.png)

### End-to-end request and data flow

![Local Offline GenAI Chatbot request and data flow](docs/diagrams/request-data-flow.png)

### Deployment and runtime topology

![Local Offline GenAI Chatbot deployment topology](docs/diagrams/deployment-topology.png)
