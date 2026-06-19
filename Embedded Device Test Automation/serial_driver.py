import serial
import time
import logging

logging.basicConfig(
    filename="logs/test.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class Device:

    def __init__(self):
        self.ser = serial.Serial('COM7', 9600, timeout=2)
        time.sleep(2)

    def send_command(self, cmd):
        logging.info(f"Sending Command: {cmd}")

        self.ser.write((cmd + "\n").encode())

        response = self.ser.readline().decode().strip()

        logging.info(f"Received Response: {response}")

        return response

    def close(self):
        self.ser.close()
        logging.info("Serial Port Closed")