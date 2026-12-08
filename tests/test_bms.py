from bms.fault_detection import detect_faults
from bms.soc_estimator import calculate_soc
import pytest

def test_Normal():
    result=detect_faults(400,10,25)
    assert result=={
        "voltage_status": "Normal",
        "battery_current_status": "Normal",
        "temperature_status": "Normal"
    }
def test_Warning():
    result=detect_faults(415,17,45)
    assert result=={
        "voltage_status": "Warning",
        "battery_current_status": "Warning",
        "temperature_status": "Warning"
    }
def test_Critical():
    result=detect_faults(425,22,55)
    assert result=={
        "voltage_status": "Critical",
        "battery_current_status": "Critical",
        "temperature_status": "Critical"
    }

def test_Mixed():
    result=detect_faults(400,10,55)
    assert result=={
        "voltage_status": "Normal",
        "battery_current_status": "Normal",
        "temperature_status": "Critical"
    }


#Calculate SOC validation


def test_SOC_Validation():
    result=calculate_soc(100,70,5,4)
    assert result == {
         "initial_stored_capacity": 70,
         "charge_consumed": 20,
         "remaining_capacity": 50,
         "final_soc": 50,
    }

def test_SOC_zero_Capacity():
    with pytest.raises(ValueError):
        result=calculate_soc(0,70,5,4)

def test_SOC_Negative_Current():
    with pytest.raises(ValueError):
        result=calculate_soc(100,70,-5,2)

def test_SOC_Negative_Duration():
    with pytest.raises(ValueError):
        result=calculate_soc(100,70,5,-2)

def test_Over_Consumption():
    with pytest.raises(ValueError):
        result=calculate_soc(100,10,5,4)