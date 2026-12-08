from battery_model.battery_signals import generate_battery_signals

def detect_faults(pack_voltage,battery_current,temperature):
    voltage_status=""
    battery_current_status=""
    temperature_status=""
    if pack_voltage>420:
        voltage_status="Critical"
    elif pack_voltage>410:
        voltage_status="Warning"
    else:
        voltage_status="Normal"
    if battery_current>20:
        battery_current_status="Critical"
    elif battery_current>15:
        battery_current_status="Warning"
    else:
        battery_current_status="Normal"
    if temperature>50:
        temperature_status="Critical"
    elif temperature>40:
        temperature_status="Warning"
    else:
        temperature_status="Normal"

    return {
        "voltage_status": voltage_status,
        "battery_current_status": battery_current_status,
        "temperature_status": temperature_status
    }

result=generate_battery_signals()
p1=result["Pack_Voltage"]
p2=result["Battery_Current"]
p3=result["Temperature"]
p1=print(detect_faults(p1,p2,p3))
