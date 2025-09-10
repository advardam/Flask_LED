import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)  # Use Broadcom pin-numbering scheme
GPIO.setwarnings(False)  # Disable warnings

LED_PIN = 17  # Pin number where the LED is connected
GPIO.setup(LED_PIN, GPIO.OUT)  # Set pin as output

# Test the LED by blinking
GPIO.output(LED_PIN, GPIO.HIGH)
time.sleep(1)
GPIO.output(LED_PIN, GPIO.LOW)
time.sleep(1)

GPIO.cleanup()  # Clean up GPIO
