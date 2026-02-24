from datetime import datetime

def temporal_rerank(results):
    current_year = datetime.now().year
    return sorted(
        results,
        key=lambda x: abs(current_year - x.metadata["year"])
    )

def retrieve_history(vectorstore, query):
    results = vectorstore.similarity_search(query, k=3)
    reranked = temporal_rerank(results)
    return "\n".join([r.page_content for r in reranked])