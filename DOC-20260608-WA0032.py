import json
import os
import datetime

DB_FILE = "ecograin_database.json"

# AI/ML Prediction Logic: Analyzes risk based on user inputs
def predict_loss(moisture, temp):
    # Mock AI logic: Higher moisture/temp = higher risk
    if moisture > 14 or temp > 30:
        return "HIGH RISK - Immediate Ventilation Required"
    return "LOW RISK - Storage Conditions Optimal"

def load_data():
    if os.path.exists(DB_FILE):
        try:
            with open(DB_FILE, "r") as f: return json.load(f)
        except: return {"inventory": []}
    return {"inventory": []}

def main():
    print("--- EcoGrain: Database & AI Supply Chain Tracker ---")
    
    # 1. Strict Input Sequence (As commanded)
    grain_type = input("Grain Type: ")
    origin = input("Origin/Supplier: ")
    storage_id = input("Storage/Warehouse ID: ")
    moisture = float(input("Moisture Level (%): "))
    temp = float(input("Temperature (Celsius): "))
    
    # 2. AI Logic Trigger
    prediction = predict_loss(moisture, temp)
    print(f"\n--- AI Analysis Result ---")
    print(f"Status: {prediction}")

    # 3. Database Update
    data = load_data()
    entry = {
        "timestamp": str(datetime.datetime.now()),
        "grain": grain_type,
        "origin": origin,
        "id": storage_id,
        "moisture": moisture,
        "temp": temp,
        "prediction": prediction
    }
    data["inventory"].append(entry)
    
    with open(DB_FILE, "w") as f: 
        json.dump(data, f, indent=4)
    print("\n✅ Database Updated Successfully.")

    # 4. Fetch History
    if input("Fetch complete audit history? (Yes/No): ").strip().lower() == 'yes':
        print("\n--- Inventory Audit Log ---")
        for record in data["inventory"]:
            print(f"[{record['timestamp']}] {record['grain']} | Status: {record['prediction']}")

if __name__ == "__main__":
    main()
