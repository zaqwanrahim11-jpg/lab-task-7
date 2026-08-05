#include <iostream>
#include <iomanip>

class PatientMonitor {
private:
    double heartRate;     // bpm
    double bloodPressure;  // mmHg (systolic)
    double deviceVoltage;  // Volts

public:
    // Constructor
    PatientMonitor(double hr = 72.0, double bp = 120.0, double v = 4.0) {
        setHeartRate(hr);
        setBloodPressure(bp);
        setDeviceVoltage(v);
    }

    // Getters
    double getHeartRate() const { return heartRate; }
    double getBloodPressure() const { return bloodPressure; }
    double getDeviceVoltage() const { return deviceVoltage; }

    // Setters with validation
    bool setHeartRate(double hr) {
        if (hr >= 40.0 && hr <= 180.0) {
            heartRate = hr;
            return true;
        }
        std::cout << "[REJECTED] Invalid Heart Rate: " << hr << " bpm (Valid: 40-180 bpm)\n";
        return false;
    }

    bool setBloodPressure(double bp) {
        if (bp >= 80.0 && bp <= 200.0) {
            bloodPressure = bp;
            return true;
        }
        std::cout << "[REJECTED] Invalid Blood Pressure: " << bp << " mmHg (Valid: 80-200 mmHg)\n";
        return false;
    }

    bool setDeviceVoltage(double v) {
        if (v >= 3.0 && v <= 5.0) {
            deviceVoltage = v;
            return true;
        }
        std::cout << "[REJECTED] Invalid Device Voltage: " << v << " V (Valid: 3.0-5.0 V)\n";
        return false;
    }

    void displayStatus() const {
        std::cout << "\n--- PATIENT MONITOR STATUS ---\n";
        std::cout << "Heart Rate     : " << heartRate << " bpm\n";
        std::cout << "Blood Pressure : " << bloodPressure << " mmHg\n";
        std::cout << "Device Voltage : " << deviceVoltage << " V\n";
    }
};

int main() {
    PatientMonitor monitor;
    monitor.displayStatus();

    std::cout << "\nSetting valid values...\n";
    monitor.setHeartRate(85.0);
    monitor.setBloodPressure(130.0);
    monitor.setDeviceVoltage(4.2);
    monitor.displayStatus();

    std::cout << "\nSetting out-of-bounds values...\n";
    monitor.setHeartRate(210.0);
    monitor.setDeviceVoltage(1.5);
    monitor.displayStatus();

    return 0;
}
