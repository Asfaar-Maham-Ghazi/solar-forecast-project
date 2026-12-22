<div align="center">

# ☀️ Solar Irradiance & Weather Shock Forecasting
### A Multi-Scale Harmonic & Deep Sequence Approach (Islamabad, 2016–2024)

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15%2B-FF6F00?logo=tensorflow&logoColor=white)](https://tensorflow.org/)
[![Plotly.js](https://img.shields.io/badge/Plotly.js-Interactive-3F4F75?logo=plotly&logoColor=white)](https://plotly.com/javascript/)
[![HTML5/CSS3](https://img.shields.io/badge/Dashboard-HTML5%20%7C%20CSS3%20%7C%20JS-E34F26?logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web)
[![Netlify Status](https://img.shields.io/badge/Netlify-Live%20Dashboard-00C7B7?logo=netlify&logoColor=white)](https://solar-forecast-project.netlify.app/)
[![Air University](https://img.shields.io/badge/Air%20University-FCAI-orange)](https://www.au.edu.pk/)

### 🌐 [Launch Live Interactive Dashboard →](https://solar-forecast-project.netlify.app/)

</div>

---

## 📌 Project Overview

Solar power integration into national grids is inherently volatile. Under clear skies, solar irradiance follows a smooth astronomical curve; however, real-world generation suffers from abrupt, non-linear drops (**weather shocks**) caused by monsoon cloudbursts, pre-monsoon dust storms, and dense winter radiation fog.

This project develops an accurate **1-hour-ahead solar irradiance forecasting system** for Islamabad, Pakistan, designed to enable preemptive **Hydro-Solar Coordination** for grid operators (WAPDA / NTDC):
- **💧 Water Conservation:** Conserve hydro-dam water when solar generation is forecasted to be high.
- **⚡ Grid Stability:** Preemptively ramp up hydro turbines before a predicted solar shortfall.
- **💰 Cost Optimization:** Avoid unnecessary activation of expensive thermal peaking plants (Economic Merit Order).

---

## 🎓 Academic Details

| Field | Detail |
| :--- | :--- |
| **Course** | DS-473: Time Series Analysis — Semester Project |
| **Instructor** | Dr. Qurat-ul-Ain |
| **Department** | Faculty of Computing & Artificial Intelligence (FCAI), Dept. of Creative Technologies |
| **Institution** | Air University, Islamabad |

### 👥 Group 12 Members
| S.No. | Student ID | Name | Role |
| :---: | :---: | :--- | :--- |
| 1 | `242884` | **Zaheem Sajid** | Member |
| 2 | `242870` | **Mesum Abbas** | Member |
| 3 | `242853` | **Asfaar Maham Ghazi** | Member |

---

## 📊 Dataset (NASA POWER API)

- **Source:** [NASA POWER](https://power.larc.nasa.gov/) (Prediction of Worldwide Energy Resources)
- **Location:** Islamabad, Pakistan (`Lat: 33.68° N, Lon: 73.04° E`)
- **Time Span:** 2016 – 2024 (Hourly Resolution, ~78,900 records)
- **Target Variable:** `ALLSKY_SFC_SW_DWN` (All-Sky Surface Shortwave Downward Irradiance, \(\text{W/m}^2\))
- **Exogenous Weather Features:** Temperature (`T2M`), Relative Humidity (`RH2M`), Surface Pressure (`PS`), Wind Speed (`WS2M`), Precipitation (`PRECTOTCORR`).

### Preprocessing Pipeline
1. **Year-wise Ingestion:** Bypassed NASA API payload limits via iterative yearly downloads and clean header parsing.
2. **Cleaning:** Replaced NASA missing flag (`-999.0`) with `NaN`, constructed a continuous `DatetimeIndex`, and engineered `hour`, `month`, `year`, and `is_day` features.
3. **Stationarity Verification:** Augmented Dickey-Fuller (ADF) tests on daytime irradiance yielded `ADF = -15.7676, p = 0.0000` (Stationary ✅), and `ADF = -16.2847` post Box-Cox transformation.
4. **Variance Stabilization:** Applied `log1p` / Box-Cox transformations to eliminate negative night-time artifacts in linear models.

---

## 🛠️ 4-Tier Modeling Methodology

### Tier 1: Holt-Winters Exponential Smoothing
- Additive trend and 24-hour seasonal smoothing (`seasonal_periods=24`) baseline.

### Tier 2: SARIMA
- Classical seasonal ARIMA with `order=(1,0,1)` and `seasonal_order=(1,0,1,24)`.

### Tier 3: Dynamic Harmonic Regression (Fourier-SARIMAX)
- Captures overlapping **daily (24h)** and **annual (365d)** seasonalities via sine/cosine Fourier harmonics (`K_daily=3`, `K_annual=2`) alongside exogenous weather variables.
- **Challenge Solved:** Raw Fourier-SARIMAX produced negative predictions at night (down to -200). Applying `log1p` transformation and non-negative clipping fixed night-time zeros, revealing linear peak dampening.

### Tier 4: Multivariate Stacked LSTM (Proposed)
- Sliding window input: `(24-hour lookback, 6 features)` scaled with `MinMaxScaler` (fit only on training data).
- **Architecture:** `LSTM(64) → Dropout(0.2) → LSTM(32) → Dropout(0.2) → Dense(16, ReLU) → Dense(1, ReLU)` with Early Stopping.
- **Why ReLU Output?** Mathematically enforces exact `0` irradiance during night hours while learning non-linear weather shocks.

---

## 🧠 Explainable AI (XAI) & Novelty

### 1. Granger Causality
Statistical tests (`lag=12`, `p = 0.0000 < 0.05`) confirmed that past changes in **Pressure, Humidity, Temperature, and Wind** significantly Granger-cause solar irradiance fluctuations, establishing them as early-warning signals.

### 2. SHAP Feature Importance
Implemented a 2D-to-3D reshaping wrapper with `KernelExplainer` to aggregate 24-hour lagged contributions for the LSTM:
1. **Irradiance (Lag)** — Primary driver
2. **Temperature** — Thermal modulation & panel efficiency
3. **Humidity** — Cloud/fog moisture signal
4. **Pressure** — Incoming weather front indicator
5. **Wind** — Cloud transit speed
6. **Rain** — Monsoon overcast shock events

---

## 📈 Experimental Results (2024 Test Set)

| Tier | Model | RMSE | MAE | MAPE | Key Observation |
| :---: | :--- | :---: | :---: | :---: | :--- |
| **Tier 1** | Holt-Winters | 45.90 | 30.08 | 25.33% | Overestimates daytime peaks. |
| **Tier 2** | SARIMA | 37.02 | 20.64 | 50.59% | Good baseline; MAPE inflated by near-zero values. |
| **Tier 3** | Fourier-SARIMAX (Raw) | 123.96 | 105.02 | 33.52% | Negative night predictions (-200). |
| **Tier 3** | Fourier-SARIMAX (Log) | 55.66 | 27.68 | 29.22% | Fixed zeros; dampened peaks. |
| **Tier 4** | **Stacked LSTM (Proposed)** | **28.77** | **13.27** | **20.13%** | 🏆 **Best performer; captures shocks & night zeros.** |

> **Key Takeaway:** Compared to the best classical baseline (SARIMA), the Stacked LSTM reduces RMSE by **~22.3%** and MAE by **~35.7%**, directly answering our core research question.

---

## 🌐 Interactive Dashboard (Custom HTML/CSS/JS + Netlify)

🔗 **Live Deployment:** [https://solar-forecast-project.netlify.app/](https://solar-forecast-project.netlify.app/)

Built with custom **HTML5, CSS3, JavaScript (ES6), and Plotly.js**, continuously deployed via **GitHub + Netlify**:

- **☀️ Live Header Sky Animation:** Simulates clear-sky solar generation vs. a periodic monsoon cloudburst shock (dimming sun, rotating rays, drifting clouds, dark storm cloud, rain streaks, lightning flash, and dynamic status badge).
- **📖 Project Overview:** Animated KPI stat cards (count-up), abstract, research questions, custom SVG 4-stage workflow flowchart with flowing connectors, and WAPDA/NTDC operational value boxes.
- **📊 Interactive EDA:** Dynamic Year (`2016–2024`) and Granularity (`Hourly / Daily / Weekly / Monthly`) selectors for irradiance plus 5 daily-averaged weather factor charts with domain annotations.
- **🤖 Modeling & XAI:** Animated RMSE comparison bars, test results table with glowing best-model row, LSTM forecast plot, Granger causality summary, and accurate SHAP plot.
- **⚡ Multi-Model Live Forecast:** 5-line interactive comparison chart plotting Actual vs. Holt-Winters, SARIMA, Fourier-SARIMAX, and LSTM across customizable zoom horizons (`12h`, `24h`, `48h`, `100h`, `336h`).
- **✨ UX Polish:** Scroll progress bar, reveal-on-scroll card animations, and interactive hover lifts.

---

## 📂 Repository Structure

```text
solar-forecast-project/
├── config.py                   # Central paths, coordinates, and constants
├── conftest.py                 # Pytest root configuration
├── requirements.txt            # Python dependencies
├── index.html                  # Custom interactive HTML/CSS/Plotly dashboard
├── data.json                   # Pre-aggregated EDA & multi-model forecast payload
├── data/
│   ├── raw/                    # Raw NASA POWER yearly records
│   └── processed/              # Cleaned hourly dataset (clean_hourly.csv)
├── notebooks/
│   └── 01_eda.ipynb            # End-to-end EDA, 4-tier models, XAI & JSON export
├── src/
│   └── data_loader.py          # Automated NASA POWER ingestion & cleaning script
├── tests/
│   ├── test_environment.py     # Environment & library sanity check
│   └── test_data_loader.py     # Unit tests for preprocessing logic
├── plots/                      # Saved publication-ready figures
│   ├── 01_eda_summary.png
│   ├── 02_baseline_forecast.png
│   ├── 04_fourier_improved.png
│   ├── 05_lstm_forecast.png
│   └── 06_shap_fixed.png
└── reports/                    # Final report & presentation assets
