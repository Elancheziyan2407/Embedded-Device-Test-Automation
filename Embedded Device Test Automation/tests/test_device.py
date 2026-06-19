from serial_driver import Device
import logging

device = Device()

def test_led_on():
    response = device.send_command("LED_ON")

    if response == "PASS":
        logging.info("LED_ON Test Passed")
    else:
        logging.error("LED_ON Test Failed")

    assert response == "PASS"


def test_led_off():
    response = device.send_command("LED_OFF")

    if response == "PASS":
        logging.info("LED_OFF Test Passed")
    else:
        logging.error("LED_OFF Test Failed")

    assert response == "PASS"


def test_temperature():
    response = device.send_command("TEMP")

    temp = int(response)

    logging.info(f"Temperature Reading: {temp}")

    assert temp > 0