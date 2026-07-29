import json
import os
import matplotlib.pyplot as plt
from src.fetch_weather import get_live_temperature
from src.router import route_standard, route_water_aware, calculate_water_cooling_cost

def run_simulation():
    print("🚀 Initializing Water-Aware AI Routing Simulation...")
    
    data_path = os.path.join("data", "data_centers.json")
    with open(data_path, "r", encoding="utf-8") as f:
        nodes = json.load(f)

    # Step 1: Fetch live weather for all data centers
    print("\n🌍 Fetching live temperatures from Open-Meteo API...")
    for node in nodes:
        node["current_temp"] = get_live_temperature(node["lat"], node["lon"])
        print(f"  • {node['name']}: {node['current_temp']}°C | Water Stress Index: {node['water_stress_index']}")

    # Step 2: Simulate 1,000 AI workloads
    total_tasks = 1000
    std_water_total = 0.0
    water_aware_total = 0.0

    for i in range(total_tasks):
        is_urgent = (i % 10 < 3) # 30% urgent real-time tasks, 70% batch workloads

        # Standard Routing
        std_node = route_standard(nodes)
        std_water_total += calculate_water_cooling_cost(std_node["current_temp"], std_node["water_stress_index"])

        # Water-Aware Routing
        wa_node = route_water_aware(nodes, is_urgent=is_urgent)
        water_aware_total += calculate_water_cooling_cost(wa_node["current_temp"], wa_node["water_stress_index"])

    savings_pct = ((std_water_total - water_aware_total) / std_water_total) * 100

    print("\n" + "="*55)
    print("📊 SIMULATION RESULTS (1,000 AI Workloads)")
    print("="*55)
    print(f"Standard Router Water Used    : {std_water_total:.2f} Liters")
    print(f"Water-Aware Router Water Used : {water_aware_total:.2f} Liters")
    print(f"💡 Total Water Saved           : {savings_pct:.1f}% Reduction!")
    print("="*55)

    # Step 3: Plot and save comparison chart
    os.makedirs("outputs", exist_ok=True)
    plt.figure(figsize=(7, 5))
    bars = plt.bar(['Standard Latency Router', 'Water-Aware Router'], 
                   [std_water_total, water_aware_total], 
                   color=['#e74c3c', '#2ecc71'])
    plt.ylabel('Evaporative Water Consumption (Liters)')
    plt.title(f'AI Workload Water Consumption (-{savings_pct:.1f}% Savings)')
    
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2.0, yval / 2, f'{yval:.1f} L', 
                 ha='center', va='bottom', color='white', fontweight='bold', fontsize=12)

    plt.tight_layout()
    chart_path = os.path.join("outputs", "water_savings_chart.png")
    plt.savefig(chart_path)
    print(f"\n📈 Comparison chart successfully saved to {chart_path}")

if __name__ == "__main__":
    run_simulation()