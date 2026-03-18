#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <DHT.h>
#include <SoftwareSerial.h>

/* ---------- OLED SETUP ---------- */
#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, -1);

/* ---------- DHT ---------- */
#define DHTPIN 4
#define DHTTYPE DHT11
DHT dht(DHTPIN, DHTTYPE);

/* ---------- PINS ---------- */
#define TRIG 9
#define ECHO 10

#define RELAY1 5
#define RELAY2 6
#define RELAY3 7
#define RELAY4 8

#define LDR A0

SoftwareSerial BT(11, 12);

/* ---------- VARIABLES ---------- */
long duration;
int distance;
int vehicleCount = 0;
bool vehiclePresent = false;

int threshold = 20;

float humidity;
int lightValue;

void setup() {
  Serial.begin(9600);
  BT.begin(9600);

  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);

  pinMode(RELAY1, OUTPUT);
  pinMode(RELAY2, OUTPUT);
  pinMode(RELAY3, OUTPUT);
  pinMode(RELAY4, OUTPUT);

  dht.begin();

  if (!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println("OLED failed");
    while (1);
  }

  display.clearDisplay();
}

/* ---------- DISTANCE FUNCTION ---------- */
int getDistance() {
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);

  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);

  duration = pulseIn(ECHO, HIGH);
  int dist = duration * 0.034 / 2;
  return dist;
}

void loop() {

  /* ---------- SENSOR READINGS ---------- */
  distance = getDistance();
  humidity = dht.readHumidity();
  lightValue = analogRead(LDR);

  /* ---------- SERIAL OUTPUT (CSV FORMAT) ---------- */
  Serial.print(distance);
  Serial.print(",");
  Serial.println(lightValue);

  /* ---------- DEBUG ---------- */
  Serial.print("Distance: ");
  Serial.print(distance);
  Serial.print(" Count: ");
  Serial.println(vehicleCount);

  /* ---------- VEHICLE DETECTION ---------- */
  if (distance < threshold && !vehiclePresent) {
    vehicleCount++;
    vehiclePresent = true;
    Serial.println("Vehicle Detected!");
  }

  if (distance > threshold + 5) {
    vehiclePresent = false;
  }

  /* ---------- TRAFFIC CONTROL ---------- */
  if (vehicleCount > 5 || distance < threshold) {
    digitalWrite(RELAY1, HIGH); // GREEN
    digitalWrite(RELAY2, LOW);
  } else {
    digitalWrite(RELAY1, LOW);
    digitalWrite(RELAY2, HIGH); // RED
  }

  /* ---------- OLED DISPLAY ---------- */
  display.clearDisplay();

  display.setTextSize(1);
  display.setTextColor(WHITE);

  display.setCursor(0, 0);
  display.print("NAMMA BENGALURU");

  display.setCursor(0, 12);
  display.print("Vehicles: ");
  display.println(vehicleCount);

  display.setCursor(0, 22);
  display.print("Distance: ");
  display.println(distance);

  display.setCursor(0, 32);
  display.print("Light: ");
  display.println(lightValue);

  display.setCursor(0, 42);
  display.print("Humidity: ");
  display.println(humidity);

  display.display();

  /* ---------- BLUETOOTH OUTPUT ---------- */
  BT.print("V:");
  BT.print(vehicleCount);
  BT.print(" D:");
  BT.print(distance);
  BT.print(" L:");
  BT.print(lightValue);
  BT.print(" H:");
  BT.println(humidity);

  delay(500);
}