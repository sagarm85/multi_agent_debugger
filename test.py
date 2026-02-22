from langchain_ollama import OllamaLLM

# Initialize the LLM
local_llm = OllamaLLM(
    model="phi3:mini",  # small enough to run on Mac
    temperature=0
)

# Prompt
prompt = ["Extract main error from this log: Job failed due to OOM"]

# Generate response (no max_new_tokens needed)
response = local_llm.generate(prompt)

# Get text
print(response.generations[0][0].text)

