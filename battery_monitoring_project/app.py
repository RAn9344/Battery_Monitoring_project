import serial
import time
import re

# ==============================
# CONFIG
# ==============================
SERIAL_PORT = "COM12"   # ⚠ Change this
BAUD_RATE = 9600

# ==============================
# SERIAL CONNECT
# ==============================
try:
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=0.5)
    time.sleep(2)
    print(f"✅ Connected to {SERIAL_PORT}")
except Exception as e:
    print("❌ Serial Connection Failed:", e)
    exit()

print("\n🚀 Live Monitoring Started...\n")

# ==============================
# LIVE LOOP
# ==============================
while True:
    try:
        if ser.in_waiting > 0:

            line = ser.readline().decode(errors="ignore").strip()

            if line:

                match = re.findall(r'\d+', line)

                if len(match) == 4:

                    T = int(match[0])
                    H = int(match[1])
                    S = int(match[2])
                    B = int(match[3])

                    # --------------------
                    # Temperature Rule
                    # --------------------
                    if T > 36:
                        temp_status = "HIGH"
                    else:
                        temp_status = "NORMAL"

                    # --------------------
                    # Humidity Rule
                    # --------------------
                    if H < 58:
                        humidity_status = "ABNORMAL"
                    else:
                        humidity_status = "NORMAL"

                    # --------------------
                    # 🔥 Solar Based Speed Logic
                    # --------------------
                    if S in [1, 2, 3]:
                        speed_label = "SLOW"
                        charging_time = 120   # minutes
                    elif S == 4:
                        speed_label = "MEDIUM"
                        charging_time = 60
                    elif 5 <= S <= 8:
                        speed_label = "FAST"
                        charging_time = 20
                    else:
                        speed_label = "NO SOLAR"
                        charging_time = 0

                    # --------------------
                    # PRINT LIVE OUTPUT
                    # --------------------
                    print("------------------------------------------------")
                    print(f"Raw Data        : {line}")
                    print(f"Temperature     : {T} → {temp_status}")
                    print(f"Humidity        : {H} → {humidity_status}")
                    print(f"Solar Voltage   : {S}")
                    print(f"Battery Voltage : {B}")
                    print(f"Charging Speed  : {speed_label}")
                    print(f"Charging Time   : {charging_time} Minutes")
                    print("------------------------------------------------\n")

        time.sleep(0.5)

    except KeyboardInterrupt:
        print("\n🛑 Monitoring Stopped")
        break

    except Exception as e:
        print("Error:", e)