import machine
import onewire
import ds18x20
import time

# --- SETUP SECTION ---
# Temperature sensor pin configuration (With internal pull-up)
data_pin = machine.Pin(28, machine.Pin.IN, machine.Pin.PULL_UP)
one_wire_bus = onewire.OneWire(data_pin)
temp_sensor = ds18x20.DS18X20(one_wire_bus)

# Gas sensor configuration (Analog Pin 26)
gas_sensor = machine.ADC(machine.Pin(26))

# LED configuration (Digital Pin 0)
led = machine.Pin(0, machine.Pin.OUT)

# BUZZER PWM CONFIGURATION (GP2 Pin)
# Using PWM forces Wokwi simulator to generate real audio frequencies
buzzer_pwm = machine.PWM(machine.Pin(2))

# Scan for connected temperature sensors
sensors = temp_sensor.scan()
print("Sensors scanned and found:", sensors)

# --- MAIN LOOP SECTION ---
while True:
    temp_sensor.convert_temp()
    gas_value = gas_sensor.read_u16()
    
    for device in sensors:
        temperature = temp_sensor.read_temp(device)
        print("Current Temperature:", temperature, "°C")
        print("Current Gas Level:", gas_value)
        
        # --- ALARM LOGIC ---
        if temperature > 25 or gas_value > 35000:
            print("ALERT: Danger detected! Siren activated.")
            
            # Flashing LED and Pulsing Audio Frequency (Siren Effect)
            led.value(1)       
            buzzer_pwm.freq(800)        # Set tone frequency to 800Hz
            buzzer_pwm.duty_u16(32768)  # Turn on sound (50% volume)
            time.sleep(0.1)    
            
            led.value(0)       
            buzzer_pwm.duty_u16(0)      # Turn off sound (0% volume)
            time.sleep(0.1)    
            
        else:
            # Safe status: Everything turned off
            led.value(0)       
            buzzer_pwm.duty_u16(0)      # Ensure buzzer is completely silent
            time.sleep(1)