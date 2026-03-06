from app.plugins.clip_model import ClipModel
from PIL import Image
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]


class PredictionService:

    def __init__(self):
        self.model = ClipModel()

    def predict(self, file_path: str):

        path = BASE_DIR / file_path

        if not path.exists():
            raise FileNotFoundError(f"Image not found: {path}")

        image = Image.open(path).convert("RGB")
        probs = self.model.predict(image)
        print(probs)

        return {"probs": probs}