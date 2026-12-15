# ☀️ Solar Irradiance & Weather Shock Forecasting
### A Multi-Scale Harmonic and Deep Sequence Approach (Islamabad, 2016–2024)

## 📌 Project Overview
The global transition toward renewable energy relies heavily on solar power integration into national grids. However, solar energy generation is inherently volatile. Under clear skies, solar irradiance follows a smooth astronomical curve. In reality, power generation suffers from abrupt, unpredictable drops (weather shocks) caused by sudden meteorological events like monsoon cloudbursts, dust storms, or dense winter fog. 

This project develops an accurate 1-hour ahead forecasting system to enable seamless **Hydro-Solar Coordination** for national energy dispatchers (like WAPDA/NTDC). By predicting sudden drops, grid operators can preemptively ramp up hydro turbines, conserve water, and avoid the use of expensive thermal power plants.

## 🎓 Academic Details
* **Course:** DS-473: Time Series Analysis (Semester Project)
* **Instructor:** Dr. Qurat-ul-Ain
* **Institution:** Air University, Islamabad — Faculty of Computing & Artificial Intelligence (FCAI), Department of Creative Technologies

### 👥 Group 12 Members
* **Zaheem Sajid** (242884) — *Group Leader*
* **Mesum Abbas** (242870)
* **Asfaar Maham Ghazi** (242853)

---

## 📊 Dataset (NASA POWER)
Real-world, hourly historical data was obtained from the official NASA POWER (Prediction of Worldwide Energy Resources) API.
* **Location:** Islamabad, Pakistan (Lat: 33.68, Lon: 73.04)
* **Time Span:** 2016 – 2024 (Hourly Resolution)
* **Variables:** Solar Irradiance (Target), Temperature, Humidity, Surface Pressure, Wind Speed, and Precipitation.

---

## 🛠️ Methodology (4-Tier Approach)
The project follows a tiered methodological approach to thoroughly analyze and solve the forecasting problem:

1. **Classical Decomposition & Preprocessing:**
   * Stationarity checks (Augmented Dickey-Fuller test) and variance stabilization via Box-Cox transformations.
   * Logarithmic transformation to handle zero-variance at night.
2. **Baseline Modeling (Tier 1 & 2):**
   * Initial benchmarks established using smoothing techniques (Holt-Winters) and classical SARIMA models.
3. **Advanced Harmonic Regression (Tier 3):**
   * Implemented Dynamic Harmonic Regression (Fourier-SARIMAX). Sine and cosine waves capture both daily (24h) and annual (365d) cycles simultaneously, while exogenous meteorological predictors account for sudden weather shocks.
4. **Deep Sequence Modeling (Tier 4):**
   * A Multivariate Stacked Long Short-Term Memory (LSTM) network was developed to capture complex, non-linear interactions among weather variables during extreme storms.

---

## 🧠 Novelty & Causal Explainability (XAI)
Most time series projects rely on simple univariate forecasting. The novelty of this project lies in its multi-scale approach combined with **Causal Explainability**:
* **Granger Causality:** Statistically proved (p-value < 0.05) that sudden changes in Pressure, Humidity, Temperature, and Wind *causally precede* drops in solar irradiance. These act as early-warning signals.
* **SHAP Values:** Utilized SHAP to explain *why* the LSTM model made specific predictions, proving that lag irradiance, temperature, and humidity heavily influence the model's decision-making during weather shocks.

---

## 📈 Results Summary
The models were evaluated on the test set (2024) using RMSE, MAE, and MAPE. 

| Model | RMSE | MAE | Remarks |
| :--- | :--- | :--- | :--- |
| **Holt-Winters** | 45.90 | 30.08 | Overestimates peaks. |
| **SARIMA** | 37.02 | 20.64 | Good baseline, but fails on sharp shocks. |
| **Fourier-SARIMAX** | 55.66 | 27.68 | Solved night-time zeros, but dampened peaks due to linear constraints. |
| **Stacked LSTM (Tier 4)** | **28.77** | **13.27** | 🏆 **Best Performer.** Perfectly captured non-linear shocks and maintained zero at night. |

---

## 📂 Project Structure
```text
solar-forecast-project/
├── config.py               # Project-wide constants & paths
├── conftest.py             # Pytest configuration
├── requirements.txt        # Python dependencies
├── data/                   # Raw and processed datasets
├── notebooks/              # Jupyter Notebooks (EDA, Modeling, XAI)
├── src/                    # Production code (data loaders, etc.)
├── tests/                  # Unit tests for environment and data
├── plots/                  # Saved figures for reports
└── dashboard/              # Streamlit application