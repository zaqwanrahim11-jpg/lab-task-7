class ECGProcessor:
    def __init__(self, amplitude: float = 1.0, frequency: float = 500.0, battery: float = 100.0):
        self._amplitude = 1.0
        self._frequency = 500.0
        self._battery = 100.0
        
        self.amplitude = amplitude
        self.frequency = frequency
        self.battery = battery

    @property
    def amplitude(self) -> float:
        return self._amplitude

    @amplitude.setter
    def amplitude(self, val: float):
        if -5.0 <= val <= 5.0:
            self._amplitude = val
        else:
            print(f"[ALERT] Invalid ECG Amplitude: {val} mV (Valid: -5.0 to +5.0 mV)")

    @property
    def frequency(self) -> float:
        return self._frequency

    @frequency.setter
    def frequency(self, val: float):
        if 100.0 <= val <= 1000.0:
            self._frequency = val
        else:
            print(f"[ALERT] Invalid Sampling Frequency: {val} Hz (Valid: 100-1000 Hz)")

    @property
    def battery(self) -> float:
        return self._battery

    @battery.setter
    def battery(self, val: float):
        if 0.0 <= val <= 100.0:
            self._battery = val
        else:
            print(f"[ALERT] Invalid Battery Level: {val}% (Valid: 0-100%)")

    def print_diagnostics(self):
        print(f"[ECG Processor] Amplitude: {self._amplitude} mV | Freq: {self._frequency} Hz | Battery: {self._battery}%")

if __name__ == "__main__":
    ecg = ECGProcessor(2.5, 250.0, 85.0)
    ecg.print_diagnostics()
    
    print("\nUpdating with invalid values...")
    ecg.amplitude = 12.0  # Invalid
    ecg.frequency = 50.0  # Invalid
    ecg.print_diagnostics()
