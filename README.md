# 🧠🔥 Burnout Predictor

A fast, transparent burnout risk screener.

No corporate wellness fluff.  
No “just meditate more” nonsense.  
Just a structured signal when your nervous system is quietly plotting rebellion.

🔗 **Live app:** [burnoutdetector.streamlit.app](https://burnoutdetector.streamlit.app/)

---

## 🚀 What It Does

Burnout Predictor estimates **burnout risk** using weighted behavioral indicators:

- Weekly work/study hours
- Workload intensity
- Sleep duration
- Break quality
- Stress levels
- Social/manager support
- Autonomy
- Role clarity
- Physical movement

It outputs:

- 📈 Risk Score (0–1)
- ⚠️ Risk Category (Low / Medium / High)
- 🧠 Top contributing drivers
- 🛠 Actionable micro-interventions
- 📊 Full scoring transparency table

No black box.  
No mystical AI.  
Just accountable modeling.

---

## 🧪 How It Works

The app uses a **transparent weighted scoring system**:

- Inputs are normalized to a 0–1 scale
- Key stressors (stress, sleep, hours) are weighted more heavily
- Score is clamped between 0 and 1
- Risk bucket is assigned using calibrated thresholds

The goal is **early detection**, not diagnosis.

Burnout is often a slow leak, not a dramatic collapse.

This tool is your warning light.

---

## ▶️ Run Locally

```bash
streamlit run app.py
```

## 📂 Inputs

The app collects:

- Numeric sliders for work, stress, and recovery
- Structured indicators for support and autonomy
- Optional scoring breakdown toggle

No dataset required.  
This is intentional.

Not everything needs to be overcomplicated to be useful.

---

## ⚠️ Important Notes

- This is a screening tool, not a medical diagnosis.
- Burnout can overlap with depression, anxiety, anemia, thyroid issues, and sleep disorders.
- If symptoms are severe or persistent, professional support matters.
- High productivity ≠ low burnout.
- Functioning ≠ thriving.

---

## 🛠 Design Philosophy

Most productivity culture worships output.  
This app measures sustainability.

Accuracy without accountability is noise.  
Performance without regulation is collapse waiting politely.

---

## 🔮 Future Improvements

- Dataset training mode (supervised ML version)
- Trend tracking over time
- Visual risk dashboards
- Multi-role calibration
- Intervention effectiveness tracking
- Burnout subtype clustering

---

## 👩‍💻 Author

Built by **Seharish Fatima** - AI-focused developer exploring where systems fail humans.

Because building intelligent systems means nothing if we ignore human limits.
