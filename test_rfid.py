import time
import RPi.GPIO as GPIO
from mfrc522 import SimpleMFRC522

reader = SimpleMFRC522()

print("Hold an RFID card or tag near the reader (Press Ctrl+C to exit)...")

try:
    while True:
        # Read the tag ID and any text stored on it
        tag_id, text = reader.read()
        
        print(f"Tag ID: {tag_id}")
        if text.strip():
            print(f"Stored Text: {text.strip()}")
        print("-" * 30)
        
        # Short delay so it doesn't spam the same tag continuously
        time.sleep(1.5)

except KeyboardInterrupt:
    print("\nExiting program.")
finally:
    GPIO.cleanup()
