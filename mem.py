from mem0 import Memory
import os
import json
from dotenv import load_dotenv
from google import genai
load_dotenv()

GEMINI_API_KEY=os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


config = {
    "version": "v1.1",
    "embedder": {
        "provider": "huggingface",
        "config": {
            "model": "sentence-transformers/all-MiniLM-L6-v2",
            "embedding_dims": 384
        }
    },
    "llm": {
        "provider": "gemini",
        "config": {"api_key": GEMINI_API_KEY,"model": "gemini-3.6-flash" }
    },

    "vector_store": {
        "provider": "qdrant",
        "config": {
            "host": "localhost",
            "port": 6333,
            "embedding_model_dims": 384
        } 
    }
}
mem_client  = Memory.from_config(config)

user_query = input("\nGive you input:\n")

search_memory = mem_client.search(query = user_query,
                                  filters={"user_id": "adil"},)

memories= [
    f"ID: {mem.get('id')}\nMemory: {mem.get('memory')}"
      for mem in search_memory.get("results",[])
]

print("\nFound Memories:\n")
for memory in memories:
    print(memory)

system_prompt=f"""Here is the context about the user:
{json.dumps(memories)}"""
response = client.models.generate_content(

            model="gemini-3.6-flash",
            config={
                        "system_instruction": system_prompt,
                    },
            contents=user_query,
            )
ai_response = response.text
print("AI response:\n",ai_response)


mem_client.add(
    user_id = "adil",
    messages=[
        {"role":"user","content":user_query},
        {"role": "assistant","content":ai_response }
    ]
)

print("\nmemory has been saved")