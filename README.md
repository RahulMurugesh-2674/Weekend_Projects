# Automotive BMS Simulation & Validation

## Project Overview

This project demonstrates a Python-based Battery Management System (BMS) simulation and validation workflow.

It simulates battery operating signals, estimates battery State of Charge (SOC), detects abnormal operating conditions, and validates the implemented logic using automated Pytest test cases.

The project applies software testing concepts used in automotive embedded systems.

## Objectives

- Simulate battery pack operating signals.
- Estimate battery State of Charge (SOC).
- Detect voltage, current, and temperature abnormalities.
- Implement warning and critical fault classification.
- Validate BMS functionality using automated test cases.
- Demonstrate structured Python project development and testing.

## Project Structure

```text
Automotive_BMS_devops/
├── battery_model/
│   ├── battery_config.py
│   └── battery_signals.py
├── bms/
│   ├── soc_estimator.py
│   └── fault_detection.py
├── tests/
│   └── test_bms.py
├── api/
├── automation/
├── reports/
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
└── README.md
```

## Implemented Features

### 1. Battery Signal Simulation
Generates sample battery operating signals:
- Pack Voltage
- Battery Current
- Temperature

### 2. SOC Estimation
Implements a simplified Coulomb Counting approach to estimate remaining battery charge.

Includes input validation for:
- Invalid battery capacity
- Invalid initial SOC
- Negative discharge current
- Negative time duration
- Charge over-consumption

### 3. Fault Detection

Classifies battery operating conditions into:

| Parameter | Warning | Critical |
|---|---:|---:|
| Pack Voltage | Above 410 V | Above 420 V |
| Battery Current | Above 15 A | Above 20 A |
| Temperature | Above 40°C | Above 50°C |

*Thresholds are illustrative values for this simulation, not production automotive safety limits.*

### 4. Automated Testing

Uses Pytest to validate:
- Normal operating conditions
- Warning conditions
- Critical conditions
- Mixed fault conditions
- Valid SOC calculation
- Invalid SOC inputs

## Technologies Used

- Python
- Pytest
- Git
- Git Bash

## Current Project Status

**Phase 1 – BMS Simulation and Validation**

- Battery signal simulation
- SOC estimation
- Fault detection
- Automated test validation

**Phase 2 – Planned**

- FastAPI monitoring interface
- Docker containerization
- Jenkins CI/CD pipeline
- GitLab integration
- Automated pipeline test reporting

## Disclaimer

This is an educational Python-based BMS simulation and validation project. It does not execute actual MATLAB/Simulink MIL or SIL simulations and is not intended for production vehicle control.

## Author

Automotive Embedded Software | Python | BMS | Test Automation | DevOps
