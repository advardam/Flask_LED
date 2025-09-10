from flask import Flask, render_template, jsonify
import RPi.GPIO as GPIO
import time

app = Flask(__name__)

# Setup the GPIO pin
GPIO.setmode(GPIO.BCM)  # Use Broadcom pin-numbering scheme
GPIO.setwarnings(False)  # Disable warnings for pin conflicts

LED_PIN = 17  # Pin number where the LED is connected
GPIO.setup(LED_PIN, GPIO.OUT)  # Set pin as output

# Route to serve the HTML page
@app.route('/')
def index():
    return render_template('index.html')  # This assumes index.html is in the templates folder

# Route to blink the LED once
@app.route('/blink', methods=['GET'])
def blink():
    try:
        GPIO.output(LED_PIN, GPIO.HIGH)  # Turn on LED
        time.sleep(1)                    # Wait for 1 second
        GPIO.output(LED_PIN, GPIO.LOW)   # Turn off LED
        return jsonify({'status': 'LED blinked'})
    except Exception as e:
        return jsonify({'error': str(e)})

# Route to turn LED on
@app.route('/led_on', methods=['GET'])
def led_on():
    try:
        GPIO.output(LED_PIN, GPIO.HIGH)  # Turn on LED
        return jsonify({'status': 'LED is on'})
    except Exception as e:
        return jsonify({'error': str(e)})

# Route to turn LED off
@app.route('/led_off', methods=['GET'])
def led_off():
    try:
        GPIO.output(LED_PIN, GPIO.LOW)   # Turn off LED
        return jsonify({'status': 'LED is off'})
    except Exception as e:
        return jsonify({'error': str(e)})

# Start Flask server
if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', port=5000, debug=True)  # Make Flask listen on all network interfaces
    except KeyboardInterrupt:
        print("\nServer stopped manually")
    finally:
        GPIO.cleanup()  # Clean up GPIO when the program is interrupted or finished
        print("\nGPIO cleaned up and program terminated.")
