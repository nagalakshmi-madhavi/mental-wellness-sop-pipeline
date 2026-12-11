
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class SOPRetriever:

    def __init__(self, file_path=None):
        if file_path is None:
            project_root = Path(__file__).resolve().parent.parent
            file_path = project_root / "knowledge_base" / "demo_sop.txt"

        self.file_path = Path(file_path)
        self.documents = []
        self.vectorizer = TfidfVectorizer()
        self.document_vectors = None

        self.load_documents()

    def load_documents(self):
        text = self.file_path.read_text(encoding="utf-8")

        sections = text.split("DEMO SOP ")

        self.documents = [
            "DEMO SOP " + section.strip()
            for section in sections
            if section.strip()
        ]

        if not self.documents:
            raise ValueError("No SOP documents found.")

        self.document_vectors = self.vectorizer.fit_transform(
            self.documents
        )

    def retrieve(self, query, top_k=3):
        if not query.strip():
            return []

        query_vector = self.vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector,
            self.document_vectors
        ).flatten()

        ranked_indices = scores.argsort()[::-1][:top_k]

        results = []

        for index in ranked_indices:
            if scores[index] > 0:
                results.append({
                    "content": self.documents[index],
                    "score": round(float(scores[index]), 3)
                })

        return results
