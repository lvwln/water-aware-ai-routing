def calculate_water_cooling_cost(temp_c, water_stress):
    """
    Thermal Physics Model:
    Above 20°C ambient, data center evaporative cooling demand 
    increases as outdoor temperatures rise.
    """
    thermal_multiplier = max(1.0, 1.0 + (temp_c - 20) * 0.12 if temp_c > 20 else 1.0)
    
    # Base estimated liters evaporated per 1,000 GPU-seconds
    base_water_liters = 0.5 
    
    return base_water_liters * thermal_multiplier * (1.0 + water_stress)

def route_standard(nodes):
    """
    Standard Router:
    Picks the data center strictly based on lowest network latency.
    """
    return min(nodes, key=lambda x: x["base_latency_ms"])

def route_water_aware(nodes, is_urgent=False):
    """
    Water-Aware Router:
    Balances Latency + Real-time Temperature + Regional Water Stress.
    """
    best_node = None
    best_score = float('inf')

    for node in nodes:
        temp = node["current_temp"]
        water_cost = calculate_water_cooling_cost(temp, node["water_stress_index"])
        latency = node["base_latency_ms"]

        if is_urgent:
            # Urgent task (e.g., real-time prompt): 80% weight on Latency, 20% on Water
            score = (latency * 0.8) + (water_cost * 20.0)
        else:
            # Batch task (e.g., model training): 85% weight on Water, 15% on Latency
            score = (latency * 0.15) + (water_cost * 85.0)

        if score < best_score:
            best_score = score
            best_node = node

    return best_node