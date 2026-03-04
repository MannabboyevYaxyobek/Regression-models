from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np
from contextlib import asynccontextmanager


# 1. Ma'lumotlar sxemasi (Validatsiya)
# Bu boshqa dasturchiga qanday ma'lumot yuborish kerakligini ko'rsatadi
class PredictionRequest(BaseModel):
    val1: float


# 2. Lifespan - Server yonganda modelni xotiraga bir marta yuklash
# Bu serverni tezlashtiradi va xotirani tejaydi
model = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model
    try:
        model = joblib.load("model.joblib")
        print("✅ Model muvaffaqiyatli yuklandi!")
    except Exception as e:
        print(f"❌ Modelni yuklashda xato: {e}")
    yield
    # Server o'chayotganda bu yerda resurslarni tozalash mumkin
    print("Cleanup bajarildi")


# 3. FastAPI ilovasini yaratish
app = FastAPI(
    title="Linear Regression Model API",
    description="Production uchun tayyorlangan AI modeli API",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def home():
    return {
        "status": "Online",
        "docs": "/docs",
        "message": "Model API xizmati ishlamoqda"
    }


@app.post("/predict")
def predict(request: PredictionRequest):
    if model is None:
        return {"error": "Model yuklanmagan"}

    # Ma'lumotni model kutadigan 2D formatga o'tkazamiz
    in_data = np.array([[request.val1]])

    # Bashorat qilish
    prediction = model.predict(in_data)

    # XATONI TUZATISH: .item() metodini ishlating
    # prediction[0] ba'zan massiv qaytaradi, .item() uni oddiy raqamga aylantiradi
    final_result = prediction.item()

    return {
        "input": request.val1,
        "prediction": float(final_result)
    }


