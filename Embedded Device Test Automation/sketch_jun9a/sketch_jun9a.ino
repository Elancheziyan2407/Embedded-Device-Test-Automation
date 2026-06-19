void setup() {

  Serial.begin(9600);

  pinMode(13, OUTPUT);
}

void loop() {

  if (Serial.available()) {

    String cmd = Serial.readStringUntil('\n');

    cmd.trim();

    if (cmd == "LED_ON") {

      digitalWrite(13, HIGH);
      Serial.println("PASS");
    }

    else if (cmd == "LED_OFF") {

      digitalWrite(13, LOW);
      Serial.println("PASS");
    }

    else if (cmd == "TEMP") {

      Serial.println("25");
    }

    else if (cmd == "VOLTAGE") {

      Serial.println("5");
    }

    else {

      Serial.println("FAIL");
    }
  }
}
