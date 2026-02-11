import random
import time

# Sahte sensörler
def read_sensors():
    return {
        "front": random.uniform(0, 100),   # cm
        "left": random.uniform(0, 100),
        "right": random.uniform(0, 100),
        "line": random.choice([0, 1])       # 1 = çizgi gördü
    }

# Basit mini sumo beyni
def decide(s):
    if s["line"] == 1:
        return "GERI KAC"
    elif s["front"] < 30:
        return "SALDIR"
    elif s["left"] < s["right"]:
        return "SOLA DON"
    else:
        return "SAGA DON"

# Simülasyon döngüsü
while True:
    sensors = read_sensors()
    action = decide(sensors)

    print("Sensör:", sensors)
    print("Karar:", action)
    print("-" * 30)

    time.sleep(1)

