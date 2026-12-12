// ÁRVORE DE NATAL GIRATÓRIA - Exposição de Robótica CEITEC (09/12/2026)
// Árvore de MDF em cima de uma engrenagem. Com a chave ligada ela gira uma volta para um lado,
// para, gira de volta e para de novo, sempre trocando o jeito de piscar as luzes e tocando
// Jingle Bells no buzzer, que toca sem parar enquanto ela estiver ligada. Ela volta pelo mesmo caminho, por isso os fios dos LEDs nunca enrolam.
// Chave desligada: motor parado, luzes apagadas e só a estrela "respirando" devagar.
// Teste pelo cabo USB: a letra i no Monitor Serial (9600) liga e desliga, igual à chave.
//
// Ligações:
//   Ponte H L298N: ENA -> pino 5 (tirar o jumper do ENA), IN1 -> pino 7, IN2 -> pino 8
//                  OUT1/OUT2 -> motor amarelo (TT); 12V -> + das pilhas; GND -> - das pilhas E GND do Arduino
//   Chave liga/desliga: perna do MEIO no pino 2, uma perna da ponta no GND
//   Buzzer: + no pino 3, - no GND
//   6 LEDs da árvore: perna longa -> resistor 220 ohms -> pinos 9, 10, 11, 12, 13 e A0; pernas curtas no GND
//      (9, 11 e 13 ficam na peça A, de baixo para cima; 10, 12 e A0 na peça B)
//   LED da estrela: perna longa -> resistor 220 ohms -> pino 6; perna curta no GND

// ── AJUSTES ──────────────────────────────────────────────────────────
const int VEL_GIRO = 110;               // velocidade girando (girando, o motor amarelo aguenta até ~80). Mais rápido: aumente
const int ARRANCADA = 170;              // empurrão para sair do lugar (era 255, estava forte). Se não sair do lugar, aumente
const unsigned long TEMPO_ARRANCADA = 200;   // ...por este tempo (ms)
const unsigned long TEMPO_GIRO = 7000;  // quanto tempo gira para cada lado (uma volta, mais ou menos)
const unsigned long TEMPO_PARADA = 2500;     // parada entre uma ida e a volta
const bool COM_MUSICA = true;           // false = sem Jingle Bells
// ─────────────────────────────────────────────────────────────────────

const int ENA = 5, IN1 = 7, IN2 = 8;
const int CHAVE = 2, BUZZER = 3, ESTRELA = 6;
const int LUZES[6] = {9, 10, 11, 12, 13, A0};   // de baixo para cima: 9 e 10, 11 e 12, 13 e A0

// Jingle Bells (James Lord Pierpont, 1857, domínio público): refrão. Duração em "tempos" de 220 ms x 2.
const int NOTA[] = {659, 659, 659, 659, 659, 659, 659, 784, 523, 587, 659,
                    698, 698, 698, 698, 698, 659, 659, 659, 659, 659, 587, 587, 659, 587, 784, 0};
const byte TEMPO[] = {2, 2, 4, 2, 2, 4, 2, 2, 3, 1, 8,
                      2, 2, 3, 1, 2, 2, 2, 1, 1, 2, 2, 2, 2, 4, 4, 8};
const int NOTAS = sizeof(NOTA) / sizeof(NOTA[0]);
const int MEIO_TEMPO = 110;

enum Fase { PARADA_ESPERA, GIRANDO, PARADA };
Fase fase = PARADA_ESPERA;
bool ligada = false, ligadaSerial = false;
bool sentido = true;                 // true = um lado, false = volta
int efeito = 0;                      // jeito de piscar da vez (0 a 3)
unsigned long inicioFase = 0, proximaNota = 0, proximoPasso = 0;
int nota = 0, passoLuz = 0;

void motor(int vel, bool frente) {
  digitalWrite(IN1, vel > 0 && frente ? HIGH : LOW);
  digitalWrite(IN2, vel > 0 && !frente ? HIGH : LOW);
  analogWrite(ENA, vel);
}

void luzes(byte padrao) {            // 6 bits, um por LED
  for (int i = 0; i < 6; i++) digitalWrite(LUZES[i], (padrao >> i) & 1);
}

void efeitoLuzes(unsigned long agora) {
  if (agora < proximoPasso) return;
  passoLuz++;
  switch (efeito) {
    case 0:  // corrida: uma luz de cada vez, subindo em espiral
      luzes(1 << (passoLuz % 6)); proximoPasso = agora + 150; break;
    case 1:  // alternado: peça A e peça B trocando
      luzes(passoLuz % 2 ? 0b010101 : 0b101010); proximoPasso = agora + 400; break;
    case 2:  // enche de baixo para cima e apaga
      { int n = passoLuz % 4; luzes(n == 0 ? 0 : (n == 1 ? 0b000011 : (n == 2 ? 0b001111 : 0b111111))); }
      proximoPasso = agora + 300; break;
    default: // pisca-pisca de verdade: cada luz sorteada
      luzes(random(64)); proximoPasso = agora + 140; break;
  }
}

void musica(unsigned long agora) {
  if (!COM_MUSICA || agora < proximaNota) return;
  int d = TEMPO[nota] * MEIO_TEMPO;
  if (NOTA[nota] > 0) tone(BUZZER, NOTA[nota], d - 25);
  proximaNota = agora + d;
  nota = (nota + 1) % NOTAS;
}

void mudaFase(Fase f, unsigned long agora) {
  fase = f;
  inicioFase = agora;
  if (f == GIRANDO) {
    motor(ARRANCADA, sentido);
  } else {
    motor(0, true);                   // a música NÃO para aqui: toca o tempo todo enquanto estiver ligada
    luzes(0b111111);                  // parada: todas acesas
  }
}

void setup() {
  pinMode(ENA, OUTPUT); pinMode(IN1, OUTPUT); pinMode(IN2, OUTPUT);
  pinMode(CHAVE, INPUT_PULLUP);
  pinMode(BUZZER, OUTPUT); pinMode(ESTRELA, OUTPUT);
  for (int i = 0; i < 6; i++) pinMode(LUZES[i], OUTPUT);
  motor(0, true);
  Serial.begin(9600);
  randomSeed(analogRead(A5));
  // teste rápido: acende tudo de baixo para cima
  for (int i = 0; i < 6; i++) { digitalWrite(LUZES[i], HIGH); delay(120); }
  analogWrite(ESTRELA, 255); delay(400);
  luzes(0); analogWrite(ESTRELA, 0);
  Serial.println(F("Arvore de Natal pronta. Chave ligada (ou letra i) = gira e pisca."));
}

void loop() {
  unsigned long agora = millis();
  while (Serial.available()) {
    char c = Serial.read();
    if (c == 'i' || c == 'I') { ligadaSerial = !ligadaSerial; Serial.println(ligadaSerial ? F("ligada") : F("desligada")); }
  }
  bool quer = digitalRead(CHAVE) == LOW || ligadaSerial;

  if (quer && !ligada) {               // acabou de ligar
    ligada = true;
    sentido = true; efeito = 0;
    nota = 0; proximaNota = agora;     // música começa do início ao ligar
    mudaFase(GIRANDO, agora);
  } else if (!quer && ligada) {        // acabou de desligar
    ligada = false;
    mudaFase(PARADA_ESPERA, agora);
    noTone(BUZZER);                    // desligou: música para
    luzes(0);
  }

  if (!ligada) {                       // esperando: só a estrela respirando
    float r = (sin(agora / 900.0) + 1) / 2;
    analogWrite(ESTRELA, 5 + r * 60);
    return;
  }

  musica(agora);                       // música sem parar, girando ou parada

  if (fase == GIRANDO) {
    if (agora - inicioFase > TEMPO_ARRANCADA) analogWrite(ENA, VEL_GIRO);   // depois do empurrão, velocidade normal
    efeitoLuzes(agora);
    analogWrite(ESTRELA, 140 + 115 * ((agora / 90) % 2));                   // estrela cintilando
    if (agora - inicioFase > TEMPO_GIRO) mudaFase(PARADA, agora);
  } else {                             // parada entre a ida e a volta
    float r = (sin(agora / 150.0) + 1) / 2;
    analogWrite(ESTRELA, 120 + r * 135);
    if (agora - inicioFase > TEMPO_PARADA) {
      sentido = !sentido;              // volta pelo mesmo caminho: os fios nunca enrolam
      efeito = (efeito + 1) % 4;
      mudaFase(GIRANDO, agora);
    }
  }
}
