import openai

def generate_embeddings(text: str, model="text-embedding-ada-002") -> list:
    """
    Gera embeddings usando o endpoint do OpenAI.
    Se for Azure OpenAI, configure openai.api_base, etc. antes.
    """
    response = openai.Embedding.create(
        model=model,
        input=text
    )
    return response["data"][0]["embedding"]
