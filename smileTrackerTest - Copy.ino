// const int greenLed = 8;
// const int redLed = 9;

// void setup() {
//   Serial.begin(9600); 
//   pinMode(greenLed, OUTPUT);
//   pinMode(redLed, OUTPUT);
  
//   // Quick startup flash to confirm connection
//   digitalWrite(greenLed, HIGH);
//   digitalWrite(redLed, HIGH);
//   delay(1000);
//   digitalWrite(greenLed, LOW);
//   digitalWrite(redLed, LOW);
// }

// void loop() {
//   if (Serial.available() > 0) {
//     char data = Serial.read();
    
//     if (data == 'S') {        // Smile detected
//       digitalWrite(greenLed, HIGH);
//       digitalWrite(redLed, LOW);
//     } 
//     else if (data == 'F') {   // Frown / Neutral detected
//       digitalWrite(greenLed, LOW);
//       digitalWrite(redLed, HIGH);
//     }
//     else if (data == 'N') {   // No face in frame
//       digitalWrite(greenLed, LOW);
//       digitalWrite(redLed, LOW);
//     }
//   }
// }
void setup() {

}

void loop() {
}
// const int greenLed = 8;
// const int redLed = 9;

// void setup() {
//   Serial.begin(9600); // Initialize serial communication at 9600 bps
//   pinMode(greenLed, OUTPUT);
//   pinMode(redLed, OUTPUT);
  
//   // Flash both LEDs on startup to verify they work
//   digitalWrite(greenLed, HIGH);
//   digitalWrite(redLed, HIGH);
//   delay(1000);
//   digitalWrite(greenLed, LOW);
//   digitalWrite(redLed, LOW);
// }

// void loop() {
//   if (Serial.available() > 0) {
//     char data = Serial.read();
    
//     if (data == 'S') {        // 'S' for Smile
//       digitalWrite(greenLed, HIGH);
//       digitalWrite(redLed, LOW);
//     } 
//     else if (data == 'F') {   // 'F' for Frown / Neutral
//       digitalWrite(greenLed, LOW);
//       digitalWrite(redLed, HIGH);
//     }
//     else if (data == 'N') {   // 'N' for No face detected (Turn both off)
//       digitalWrite(greenLed, LOW);
//       digitalWrite(redLed, LOW);
//     }
//   }
// }