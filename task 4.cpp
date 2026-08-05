#include <iostream>

class Pacemaker {
private:
    int pacingRate;        // ppm (30-180)
    double pulseWidth;     // ms (0.1-2.0)
    double outputVoltage;  // Volts (2.0-5.0)

public:
    Pacemaker(int rate = 70, double width = 0.5, double voltage = 3.3) {
        setPacingRate(rate);
        setPulseWidth(width);
        setOutputVoltage(voltage);
    }

    int getPacingRate() const { return pacingRate; }
    double getPulseWidth() const { return pulseWidth; }
    double getOutputVoltage() const { return outputVoltage; }

    bool setPacingRate(int r) {
        if (r >= 30 && r <= 180) {
            pacingRate = r;
            return true;
        }
        std::cout << "[PACEMAKER ERROR] Invalid Pacing Rate: " << r << " ppm (Valid: 30-180 ppm)\n";
        return false;
    }

    bool setPulseWidth(double w) {
        if (w >= 0.1 && w <= 2.0) {
            pulseWidth = w;
            return true;
        }
        std::cout << "[PACEMAKER ERROR] Invalid Pulse Width: " << w << " ms (Valid: 0.1-2.0 ms)\n";
        return false;
    }

    bool setOutputVoltage(double v) {
        if (v >= 2.0 && v <= 5.0) {
            outputVoltage = v;
            return true;
        }
        std::cout << "[PACEMAKER ERROR] Invalid Voltage: " << v << " V (Valid: 2.0-5.0 V)\n";
        return false;
    }

    void printTelemetry() const {
        std::cout << "[PACEMAKER MONITOR] Rate: " << pacingRate 
                  << " ppm | Pulse Width: " << pulseWidth 
                  << " ms | Output: " << outputVoltage << " V\n";
    }
};

int main() {
    Pacemaker pm(75, 0.4, 3.5);
    pm.printTelemetry();

    std::cout << "\nAttempting invalid parameter programming...\n";
    pm.setPacingRate(220);
    pm.setPulseWidth(3.5);
    pm.printTelemetry();
    return 0;
}
