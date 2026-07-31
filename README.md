# Memory-Based AI Chatbot with Mem0

A simple Python project that demonstrates how to build an AI chatbot with long-term memory using Mem0, Google Gemini, and Qdrant.

The chatbot retrieves relevant past conversations before generating a response, allowing it to maintain context across interactions. After each conversation, new information is automatically stored for future use.

## Features

* Long-term memory using Mem0
* AI-powered responses with Google Gemini
* Semantic memory retrieval
* Automatic memory storage
* Local vector database using Qdrant

## Tech Stack

* Python
* Mem0
* Google Gemini API
* Qdrant
* Sentence Transformers

## Setup

1. Clone the repository.
2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```
3. Add your Gemini API key to the `.env` file.
4. Start Qdrant:

   ```bash
   docker compose up -d
   ```
5. Run the application:

   ```bash
   python mem.py
   ```

The chatbot is now ready to retrieve and store memories, enabling more personalized and context-aware conversations.
