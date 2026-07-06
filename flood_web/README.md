# 🌊 FloodSense AI — Web Version

AI-Based Flood Prediction and Alert System (Flask Website)

---

## 📁 Folder Structure

```
flood_web/
│
├── app.py                  ← Flask backend (run this)
├── flood_data.csv          ← Dataset (50 Indian cities)
├── flood_model.pkl         ← Pre-trained ML model
├── requirements.txt        ← Python dependencies
│
├── templates/
│   └── index.html          ← Main webpage
│
└── static/
    ├── css/
    │   └── style.css       ← Dark ocean-themed UI
    └── js/
        └── main.js         ← Prediction logic + animations
```

---

## ▶️ How to Run

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Start the web server
```bash
python app.py
```

### Step 3 — Open in browser
```
http://127.0.0.1:5000
```

---

## 🖥️ How to Use the Website

1. You will see a list of all 50 available cities as clickable chips
2. **Click any city chip** OR **type a city name** in the search box
3. Click **ANALYZE** (or press Enter)
4. The system will:
   - Fetch environmental data automatically
   - Display it in a clean data grid
   - Show the flood probability on an animated gauge
   - Classify risk as 🔴 HIGH / 🟡 MODERATE / 🟢 LOW
   - List actionable alert recommendations

---

## 🌐 API Endpoint

The Flask backend exposes one API endpoint:

**POST /predict**
```json
Request:  { "location": "Mumbai" }

Response: {
  "location": "Mumbai",
  "probability": 90.6,
  "risk": "HIGH",
  "icon": "🔴",
  "env": { "Rainfall": "220 mm", ... },
  "tips": ["Evacuate low-lying areas...", ...]
}
```

---

## 🎨 Website Features

- Animated rain drops and wave background
- Animated arc gauge showing flood probability
- 50-city clickable chip selector
- Color-coded risk banner (red / amber / green)
- Environmental data grid with all sensor readings
- Actionable tip cards per risk level
- Fully responsive (works on mobile too)
- Dark deep-ocean aesthetic

---

## 📦 Dependencies

| Package      | Purpose                        |
|--------------|--------------------------------|
| Flask        | Web server / routing           |
| pandas       | CSV data loading               |
| scikit-learn | RandomForestRegressor model    |
