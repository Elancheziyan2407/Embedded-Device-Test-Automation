# Embedded Device Test Automation

## Overview

A Python-based automated testing framework for validating embedded devices using UART communication. The framework automates test execution, validates device responses, and generates reports for analysis.

## Objectives

- Automate embedded device testing
- Validate firmware functionality
- Reduce manual testing effort
- Generate automated test reports
- Improve testing efficiency and reliability

## Features

- Automated test execution using PyTest
- UART communication using PySerial
- Device response validation
- HTML report generation
- Excel report generation
- Test execution logging
- Regression testing support

## Technologies

- Python
- PyTest
- PySerial
- Pandas
- OpenPyXL
- Arduino Uno

## Workflow

1. Python sends test commands to the device through UART.
2. Arduino receives and processes the commands.
3. Device sends responses back to the framework.
4. The framework compares actual and expected results.
5. Test results are logged and stored.
6. HTML and Excel reports are generated automatically.

## Test Cases

- LED ON Validation
- LED OFF Validation
- Temperature Validation
- Voltage Validation

## Testing

The framework validates device functionality through automated execution of predefined test cases and generates detailed test reports for analysis.

## Results

- Successful UART communication established
- Automated execution of test cases achieved
- Pass/Fail validation implemented
- HTML and Excel reports generated
- Reduced manual testing effort
- Improved test repeatability and consistency
