class PatientMonitor:
    def __init__(self, heart_rate: float = 72.0, blood_pressure: float = 120.0, voltage: float = 4.0):
        self._heart_rate = 72.0
        self._blood_pressure = 120.0
        self._voltage = 4.0
        
        # Use setters for validation during initialization
        self.heart_rate = heart_rate
        self.blood_pressure = blood_pressure
        self.voltage = voltage

    @property
    def heart_rate(self) -> float:
        return self._heart_rate

    @heart_rate.setter
    def heart_rate(self, value: float):
        if 40.0 <= value <= 180.0:
            self._heart_rate = value
        else:
            print(f"[REJECTED] Invalid Heart Rate: {value} bpm (Valid: 40-180 bpm)")

    @property
    def blood_pressure(self) -> float:
        return self._blood_pressure

    @blood_pressure.setter
    def blood_pressure(self, value: float):
        if 80.0 <= value <= 200.0:
            self._blood_pressure = value
        else:
            print(f"[REJECTED] Invalid Blood Pressure: {value} mmHg (Valid: 80-200 mmHg)")

    @property
    def voltage(self) -> float:
        return self._voltage

    @voltage.setter
    def voltage(self, value: float):
        if 3.0 <= value <= 5.0:
            self._voltage = value
        else:
            print(f"[REJECTED] Invalid Device Voltage: {value} V (Valid: 3.0-5.0 V)")

    def display_status(self):
        print("\n--- PATIENT MONITOR STATUS ---")
        print(f"Heart Rate     : {self._heart_rate} bpm")
        print(f"Blood Pressure : {self._blood_pressure} mmHg")
        print(f"Device Voltage : {self._voltage} V")

# Demonstration
if __name__ == "__main__":
    monitor = PatientMonitor()
    monitor.display_status()
    
    print("\nAttempting valid update...")
    monitor.heart_rate = 85.0
    monitor.blood_pressure = 130.0
    monitor.voltage = 4.2
    monitor.display_status()
    
    print("\nAttempting out-of-range update...")
    monitor.heart_rate = 220.0  # Rejected
    monitor.voltage = 2.1       # Rejected
    monitor.display_status()
