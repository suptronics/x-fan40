#!/usr/bin/env python3
"""
SupTronics X-FAN40 PWM Fan Control for Raspberry Pi 5
Checks temperature every 3 seconds
Compatible with Debian version13 (trixie)
"""

import time
import signal
import sys
from gpiozero import PWMOutputDevice

class SimpleFanController:
    def __init__(self, pwm_pin=13):
        self.shutdown = False
        self.fan = PWMOutputDevice(pwm_pin)
        
        signal.signal(signal.SIGTERM, self.signal_handler)
        signal.signal(signal.SIGINT, self.signal_handler)
    
    def get_temp(self):
        try:
            with open('/sys/class/thermal/thermal_zone0/temp', 'r') as f:
                return float(f.read().strip()) / 1000.0
        except:
            return 25.0
    
    def run(self):
        last_pwm = -1
        
        while not self.shutdown:
            temp = self.get_temp()
            
            # Simple PWM calculation
            if temp < 30:
                pwm = 0.0
            elif temp > 75:
                pwm = 1.0
            elif temp > 60:
                pwm = 0.8
            elif temp > 50:
                pwm = 0.6
            elif temp > 40:
                pwm = 0.4
            else:
                pwm = 0.3
            
            # Update only if changed
            if pwm != last_pwm:
                self.fan.value = pwm
                last_pwm = pwm
            
            # Long sleep - main CPU saving
            time.sleep(3)
    
    def signal_handler(self, signum, frame):
        self.shutdown = True
        self.fan.value = 0
        self.fan.close()

if __name__ == "__main__":
    SimpleFanController(pwm_pin=13).run()