from sentence_transformers import SentenceTransformer
import torch

class ModelLoader:
    def __init__(self):
        print("Loading NLP Embedding Model...")
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2",
            device=self.device
        )
        print("Model Loaded Successfully!")

    def get_embedding(self, text: str):
        return self.model.encode(text)
