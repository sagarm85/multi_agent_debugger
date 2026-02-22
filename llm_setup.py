from langchain_ollama import OllamaLLM

def get_local_llm():
    """
    Initialize a local Ollama LLM using phi3:mini (safe on Intel Mac)
    """
    local_llm = OllamaLLM(
        model="phi3:mini",  # smaller model for local demo
        temperature=0
    )
    return local_llm
