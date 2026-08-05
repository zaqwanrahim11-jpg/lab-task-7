class Pacemaker:
    def __init__(self, rate: int = 70, width: float = 0.5, voltage: float = 3.3):
        self._pacing_rate = 70
        self._pulse_width = 0.5
        self._output_voltage = 3.3
        
        self.pacing_rate = rate
        self.pulse_width = width
        self.output_voltage = voltage

    @property
    def pacing_rate(self) -> int:
        return self._pacing_rate

    @pacing_rate.setter
    def pacing_rate(self, r: int):
        if 30 <= r <= 180:
            self._pacing_rate = r
        else:
            print(f"[PACEMAKER ERROR] Invalid Pacing Rate: {r} ppm (Valid: 30-180 ppm)")

    @property
    def pulse_width(self) -> float:
        return self._pulse_width

    @pulse_width.setter
    def pulse_width(self, w: float):
        if 0.1 <= w <= 2.0:
            self._pulse_width = w
        else:
            print(f"[PACEMAKER ERROR] Invalid Pulse Width: {w} ms (Valid: 0.1-2.0 ms)")

    @property
    def output_voltage(self) -> float:
        return self._output_voltage

    @output_voltage.setter
    def output_voltage(self, v: float):
        if 2.0 <= v <= 5.0:
            self._output_voltage = v
        else:
            print(f"[PACEMAKER ERROR] Invalid Voltage: {v} V (Valid: 2.0-5.0 V)")

    def print_telemetry(self):
        print(f"[PACEMAKER MONITOR] Rate: {self._pacing_rate} ppm | Pulse Width: {self._pulse_width} ms | Output: {self._output_voltage} V")

if __name__ == "__main__":
    pm = Pacemaker(75, 0.4, 3.5)
    pm.print_telemetry()
    
    print("\nAttempting invalid parameter programming...")
    pm.pacing_rate = 220
    pm.pulse_width = 3.5
    pm.print_telemetry()
