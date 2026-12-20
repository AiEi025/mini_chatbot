import json
import sys
from pathlib import Path
from threading import RLock

sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent)
)

from langchain_chroma import Chroma
from langchain_classic.retrievers import EnsembleRetriever
from langchain_huggingface import HuggingFaceEmbeddings


class RAG:

    def __init__(self):
        self.BASEPATH = Path(__file__).resolve().parent.parent / ".chroma_db"
        self.PATH_COLLECTION = Path(__file__).resolve().parent.parent / "collection.json"
        self._cache_lock = RLock()
        # Retriever در ابتدا وجود ندارد
        self._retriever_cache = {}

        # Embedding model
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-mpnet-base-v2",
            model_kwargs={"local_files_only": True},
            encode_kwargs={"normalize_embeddings": True},
        )

    def find_retrieve(self, query: str, thread_id: str) -> str:

        try:
            with open(self.PATH_COLLECTION, "r", encoding="utf-8") as r:
                data = json.load(r)
        except FileNotFoundError:
            return "فایل فهرست کالکشن‌ها پیدا نشد."
        except json.JSONDecodeError:
            return "فایل فهرست کالکشن‌ها معتبر نیست."
    
        collection_names = data.get(thread_id, [])
    
        if not collection_names:
            return "هیچ فایلی برای این گفتگو یافت نشد."
    
        retrievers = []
    
        for name in collection_names:
            cache_key = (thread_id, name)
    
            with self._cache_lock:
                retriever = self._retriever_cache.get(cache_key)
    
                if retriever is None:
                    collection_path = self.BASEPATH / thread_id / name
    
                    if not collection_path.exists():
                        continue
                    
                    vectorstore = Chroma(
                        embedding_function=self.embeddings,
                        persist_directory=str(collection_path),
                        collection_name=name,
                    )
    
                    retriever = vectorstore.as_retriever(
                        search_kwargs={"k": 3}
                    )
    
                    self._retriever_cache[cache_key] = retriever
    
            retrievers.append(retriever)
    
        if not retrievers:
            return "هیچ دادهٔ قابل بازیابی‌ای پیدا نشد."
    
        ensemble = EnsembleRetriever(
            retrievers=retrievers,
            weights=[1.0] * len(retrievers),
        )
    
        docs = ensemble.invoke(query)
        docs = docs[:5]
    
        return "\n\n---\n\n".join(
            doc.page_content for doc in docs
        )