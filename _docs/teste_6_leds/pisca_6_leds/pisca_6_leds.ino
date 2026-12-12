// PISCA COM 6 LEDS - teste da árvore de Natal (CEITEC)
// Ligação: cada LED com resistor de 220 ohms nos pinos 13, 12, 11, 10, 9 e A0.
// Todas as pernas curtas na fileira azul (-) da protoboard, ligada no GND da placa.
//
// O que faz:
//   1) acende um LED de cada vez (e escreve no Monitor Serial qual está aceso)
//   2) pisca os 6 juntos 3 vezes
//   e repete.

const int LEDS[6] = {13, 12, 11, 10, 9, A0};
const char* NOMES[6] = {"13", "12", "11", "10", "9", "A0"};

void setup() {
  Serial.begin(9600);
  for (int i = 0; i < 6; i++) pinMode(LEDS[i], OUTPUT);
  Serial.println("Pisca com 6 LEDs pronto");
}

void loop() {
  // um de cada vez
  for (int i = 0; i < 6; i++) {
    Serial.print("Aceso: pino ");
    Serial.println(NOMES[i]);
    digitalWrite(LEDS[i], HIGH);
    delay(500);
    digitalWrite(LEDS[i], LOW);
  }

  // os 6 juntos, 3 vezes
  for (int vez = 0; vez < 3; vez++) {
    for (int i = 0; i < 6; i++) digitalWrite(LEDS[i], HIGH);
    delay(400);
    for (int i = 0; i < 6; i++) digitalWrite(LEDS[i], LOW);
    delay(400);
  }
}
