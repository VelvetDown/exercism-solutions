"""Functions to prevent a nuclear accident"""

def is_criticality_balanced(temperature, neutrons_emitted):
    """Returns True if all criticality conditions are being attended"""
    
    if temperature < 800 and neutrons_emitted > 500 and (temperature * neutrons_emitted) < 500000:
        return True
    else:
        return False

def reactor_efficiency(voltage, current, theoretical_max_power):
    """Measures the efficiency of the nuclear reactor based on variables"""

    generated_power = voltage * current
    efficiency = (generated_power / theoretical_max_power)

    if efficiency >= 0.8:
        return "green"
    elif 0.6 <= efficiency < 0.8:
        return "orange"
    elif 0.3 <= efficiency < 0.6:
        return "red"
    else:
        return "black"

def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """System of security that informs the current state of the reactor"""

    product = temperature * neutrons_produced_per_second
    if product < (0.9 * threshold):
        return "LOW"
    elif (0.9 * threshold) <= product <= (1.1 * threshold):
        return "NORMAL"
    else:
        return "DANGER"
    