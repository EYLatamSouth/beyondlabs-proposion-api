import logging
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
from azure_search_utils.openai_utils import generate_embeddings

logger = logging.getLogger(__name__)

def upload_document_to_search(
    search_endpoint: str,
    search_key: str,
    index_name: str,
    doc_id: str,
    filename: str,
    content: str,
    metadata: dict = None
) -> dict:
    """
    Gera embeddings e envia ao Azure Cognitive Search no campo content_vector.
    """
    client = SearchClient(
        endpoint=search_endpoint,
        index_name=index_name,
        credential=AzureKeyCredential(search_key)
    )

    emb = generate_embeddings(content)
    if not metadata:
        metadata = {}

    doc = {
        "id": doc_id,
        "filename": filename,
        "content": content,
        "content_vector": emb,
        # Copia metadados extras para doc
    }
    doc.update(metadata)

    logger.info(f"Uploading doc {doc_id} to index {index_name}")
    result = client.upload_documents(documents=[doc])
    return result
