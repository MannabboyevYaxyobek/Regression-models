# 📈 Linear Regression Model (with FastAPI API)

Ushbu loyiha **Linear Regression** algoritmi yordamida ma'lumotlar asosida bashorat qilish va modelni **FastAPI** orqali API xizmatiga aylantirish uchun ishlab chiqilgan.

---

## 🚀 Loyiha haqida

Loyiha ikki asosiy qismdan iborat:

### 🔹 Model Training
- Model **Google Colab** muhitida o‘qitilgan
- Machine Learning modeli train qilinib, `joblib` yordamida saqlangan
- Dataset ustida tahlil va vizualizatsiya ishlari bajarilgan

### 🔹 API Serving
- Tayyor model **FastAPI backend** orqali ishga tushiriladi
- Model real vaqt rejimida bashorat beradi
- API endpoint orqali qiymat yuborib natija olish mumkin

---

## 🛠 Texnologiyalar

### 📊 Model training uchun
- `numpy`
- `pandas`
- `scikit-learn`
- `matplotlib.pyplot`
- `seaborn`

### ⚙️ API xizmati uchun
- `FastAPI`
- `Uvicorn`
- `Joblib`

---

## 📊 Dataset

**Dataset nomi:** `reklama_sales.csv`

**Tavsif:**

Dataset Mohidev kompaniyasiga tegishli bo‘lib, unda:
- kurslar sotuvi
- reklama platformalariga ajratilgan xarajatlar
- marketing va sotuv o‘rtasidagi bog‘liqlik

ma’lumotlari mavjud.

---

## 📈 Dataset tahlili

### 🔹 Korrelyatsiya va bog‘liqlik grafiklari

Dataset ustida quyidagi analizlar bajarildi:
- Feature correlation analysis
- Regression relationship visualization
- Data distribution analysis

<img width="902" height="344" alt="dataset" src="https://github.com/user-attachments/assets/ec022077-ff81-4a94-b1f0-052e5806c153" />

<img width="907" height="302" alt="correlation" src="https://github.com/user-attachments/assets/6988d4fc-be50-43b7-8740-4417fd6e3560" />

<img width="771" height="431" alt="visualization" src="https://github.com/user-attachments/assets/03887d27-ea51-489b-ac0b-6046b2678078" />

---

## 🎯 Model aniqligi

Model baholash natijalari:

- **MAE (Mean Absolute Error)** = `2.037955356968121`
- **RMSE (Root Mean Squared Error)** = `2.5103822386472214`

### 📊 Bashorat natijalari

<img width="1697" height="542" alt="results" src="https://github.com/user-attachments/assets/bcf50f96-de76-45fb-8f2a-43277c418cc4" />

---

## 💻 Lokalda ishga tushirish

Quyidagi bosqichlarni bajaring:

### 1️⃣ Repozitoriyani klonlash    

```bash
git clone https://github.com/MannabboyevYaxyobek/Regression-models.git
cd Regression-models
