import time
import random
import urllib.request

print("IoT Device Simulator Started! Press Ctrl+C to exit.\n")

while True:
    # 1. Generate realistic random temperature and voltage spikes
    fake_temp = round(random.uniform(22.0, 31.5), 1)
    fake_volt = round(random.uniform(3.1, 3.4), 2)
    
    # 2. Package the values into your server's custom query URL format
    target_url = f"http://localhost:8000/log?device=ESP32_Node2&temp={fake_temp}&volt={fake_volt}"
    
    try:
        # 3. Silently trigger the server to log the background telemetry parameters
        urllib.request.urlopen(target_url)
        print(f" Sent -> Temp: {fake_temp}°C | Volt: {fake_volt}V")
    except Exception as e:
        print("❌ Error: Could not connect to server. Is app.py running?")
        
    # 4. Wait 3 seconds before sending the next telemetry reading
    time.sleep(3)
