import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class RecipeRetriever:
    def __init__(self, data_path: str = "data/recipes.json"):
        with open(data_path, "r", encoding="utf-8") as f:
            self.recipes = json.load(f)
        self.docs = [" ".join(r.get("ingredients", [])) + " " + r.get("title", "") for r in self.recipes]
        self.vectorizer = TfidfVectorizer().fit(self.docs)
        self.doc_vectors = self.vectorizer.transform(self.docs)

    def query(self, ingredients: list, top_k: int = 1):
        q = " ".join(ingredients)
        qv = self.vectorizer.transform([q])
        sims = cosine_similarity(qv, self.doc_vectors).flatten()
        best_idx = sims.argsort()[::-1][:top_k]
        results = []
        for idx in best_idx:
            results.append({"score": float(sims[idx]), "recipe": self.recipes[idx]})
        return results
