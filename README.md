# 🌊 HydroRoute AI: Water-Aware Compute Router

> **"Breaking the Wall of AI Freshwater Evaporation"**  
> *Proof-of-Concept Project for Falling Walls Lab 2026*

---

##  Problem Overview
Hyperscale data centers consume and evaporate **up to 500 mL of potable water per 20–50 Generative AI prompts** for thermal cooling. As AI workload demand surges globally, data centers strain local groundwater tables—especially in drought-prone regions. 

Current cloud routing architectures schedule workloads based strictly on **network latency and server load**, ignoring local outdoor temperatures and regional water stress indices.

---

##  The Solution: HydroRoute AI
**HydroRoute AI** is an intelligent algorithmic routing layer that dynamically dispatches AI compute workloads based on real-time climate telemetry:

- **Urgent Workloads (e.g., real-time user prompts):** Routed with priority on low latency.
- **Batch Workloads (e.g., model fine-tuning, batch inference):** Dynamically shifted to data center nodes operating in cooler time zones or low-water-stress regions.

By avoiding peak thermal periods that trigger aggressive evaporative cooling, HydroRoute AI significantly cuts water consumption without hardware overhauls.

---

##  Proof of Concept Results

Simulated **1,000 synthetic AI workloads** across a global network of 10 data centers (including Dallas, Phoenix, Reykjavik, Tokyo, and Bengaluru) using live outdoor temperatures fetched from the **Open-Meteo API**.

### Benchmark Comparison
![Water Savings Chart](outputs/water_savings_chart.png)

- **Standard Latency Router:** ~2,800.9 Liters evaporated
- **HydroRoute AI:** ~700.4 Liters evaporated
- **Total Impact:** **75.0% Reduction in Cooling Water Usage**

---

##  Project Structure

```text
water-aware-ai-routing/
├── data/
│   └── data_centers.json       # 10 global data centers with coordinates & water stress
├── src/
│   ├── fetch_weather.py        # Live weather fetching via Open-Meteo API
│   └── router.py               # Standard vs Water-Aware routing algorithms
├── outputs/
│   └── water_savings_chart.png # Generated simulation results chart
├── main.py                     # Execution script & simulation benchmark
└── README.md                   # Documentation


 How to Run Locally
Bash
# 1. Clone repository
git clone [https://github.com/lvwln/water-aware-ai-routing.git](https://github.com/lvwln/water-aware-ai-routing.git)
cd water-aware-ai-routing

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run simulation
python main.py