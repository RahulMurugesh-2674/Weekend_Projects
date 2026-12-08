from battery_model.battery_signals import generate_battery_signals

def calculate_soc(battery_capacity, initial_soc, discharge_current, time_duration):
    # Validate inputs (raise when they are INVALID)
    if battery_capacity <= 0:
        raise ValueError("Battery capacity must be greater than 0")
    if not (0 <= initial_soc <= 100):
        raise ValueError("Initial SoC must be between 0 and 100")
    if discharge_current < 0:
        raise ValueError("Discharge current cannot be negative")
    if time_duration < 0:
        raise ValueError("Time duration cannot be negative")

    initial_stored_capacity = (battery_capacity * initial_soc) / 100
    charge_consumed = discharge_current * time_duration

    if charge_consumed > initial_stored_capacity:
        raise ValueError("Charge consumed is greater than initial stored capacity")

    remaining_capacity = initial_stored_capacity - charge_consumed
    final_soc = (remaining_capacity / battery_capacity) * 100

    return {
        "initial_stored_capacity": initial_stored_capacity,
        "charge_consumed": charge_consumed,
        "remaining_capacity": remaining_capacity,
        "final_soc": final_soc,
    }

result=generate_battery_signals()
p1=result["Battery_Current"]
print(calculate_soc(60,90,p1,2))