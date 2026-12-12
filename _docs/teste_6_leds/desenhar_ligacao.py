# Desenha a ligação do pisca com 6 LEDs (protoboard + Arduino Uno) em SVG
import os
W, H = 1440, 860
PASSO = 36
def cx(col): return 100 + (col - 1) * PASSO
TRILHO = 90                       # fileira azul (-)
LIN = {"a": 140, "b": 170, "c": 200, "d": 230, "e": 260}
s = []
add = s.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif">')
add(f'<rect width="{W}" height="{H}" fill="#f0f4f8"/>')

# ---------- protoboard ----------
add('<rect x="70" y="55" width="1300" height="235" rx="12" fill="#ffffff" stroke="#b9c3d0" stroke-width="2"/>')
add(f'<line x1="85" y1="{TRILHO-14}" x2="1355" y2="{TRILHO-14}" stroke="#2563eb" stroke-width="3"/>')
add(f'<text x="80" y="{TRILHO+5}" font-size="20" font-weight="bold" fill="#2563eb" text-anchor="end">−</text>')
add(f'<text x="1362" y="{TRILHO-20}" font-size="15" fill="#2563eb" text-anchor="end">fileira azul (−) = GND</text>')
for col in range(1, 35):
    add(f'<rect x="{cx(col)-4}" y="{TRILHO-4}" width="8" height="8" fill="#9aa5b4"/>')
    for l, y in LIN.items():
        add(f'<rect x="{cx(col)-4}" y="{y-4}" width="8" height="8" fill="#c9d1dc"/>')
    if col % 5 == 0 or col == 1:
        add(f'<text x="{cx(col)}" y="283" font-size="12" fill="#7a8696" text-anchor="middle">{col}</text>')
for l, y in LIN.items():
    add(f'<text x="86" y="{y+5}" font-size="13" fill="#7a8696" text-anchor="middle">{l}</text>')

# ---------- Arduino ----------
add('<rect x="300" y="470" width="820" height="300" rx="16" fill="#0f7a8a" stroke="#0b5b67" stroke-width="3"/>')
add('<rect x="260" y="560" width="70" height="80" rx="6" fill="#c0c7cf"/>')   # USB
add('<text x="295" y="660" font-size="13" fill="#3b4652" text-anchor="middle">USB</text>')
add('<text x="710" y="640" font-size="30" font-weight="bold" fill="#ffffff" text-anchor="middle">ARDUINO UNO</text>')
add('<text x="710" y="672" font-size="17" fill="#d6f3f6" text-anchor="middle">(placa nova)</text>')
cima = ["AREF", "GND", "13", "12", "11", "10", "9", "8", "", "7", "6", "5", "4", "3", "2", "1", "0"]
px = {}
x = 420
for nome in cima:
    if nome:
        usado = nome in ("GND", "13", "12", "11", "10", "9")
        add(f'<rect x="{x-9}" y="491" width="18" height="18" fill="{"#f5a623" if usado else "#1b2a3d"}" stroke="#0b1520"/>')
        add(f'<text x="{x}" y="530" font-size="14" font-weight="{"bold" if usado else "normal"}" fill="#ffffff" text-anchor="middle">{nome}</text>')
        px[nome] = x
    x += 34
baixo = ["IORF", "RST", "3V3", "5V", "GND", "GND", "VIN", "", "A0", "A1", "A2", "A3", "A4", "A5"]
x = 560
for nome in baixo:
    if nome:
        usado = nome == "A0"
        add(f'<rect x="{x-9}" y="731" width="18" height="18" fill="{"#f5a623" if usado else "#1b2a3d"}" stroke="#0b1520"/>')
        add(f'<text x="{x}" y="722" font-size="13" font-weight="{"bold" if usado else "normal"}" fill="#ffffff" text-anchor="middle">{nome}</text>')
        px["b" + nome] = x
    x += 34

# ---------- LEDs, resistores e fios ----------
leds = [  # (pino, coluna, cor do LED, cor do fio, altura do fio)
    ("13", 3,  "#e74c3c", "#e74c3c", 430),
    ("12", 8,  "#27ae60", "#27ae60", 410),
    ("11", 13, "#f1c40f", "#d4a20a", 390),
    ("10", 18, "#3b82f6", "#3b82f6", 350),
    ("9",  23, "#f8fafc", "#8e44ad", 370),
    ("A0", 28, "#e74c3c", "#e67e22", 330),
]
def fio(pts, cor):
    d = " ".join(f"{a},{b}" for a, b in pts)
    add(f'<polyline points="{d}" fill="none" stroke="{cor}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')

# GND da placa até a fileira azul
fio([(px["GND"], 500), (px["GND"], 450), (40, 450), (40, TRILHO), (cx(1), TRILHO)], "#111111")
add(f'<text x="48" y="478" font-size="15" font-weight="bold" fill="#111">fio preto: GND → fileira azul</text>')

for pino, col, cor_led, cor_fio, nivel in leds:
    xc, xr, xl = cx(col), cx(col + 2), cx(col + 3)
    # fio do pino até a linha e da coluna
    if pino == "A0":
        fio([(px["bA0"], 740), (px["bA0"], 810), (1412, 810), (1412, nivel), (xc, nivel), (xc, LIN["e"])], cor_fio)
    else:
        fio([(px[pino], 500), (px[pino], nivel), (xc, nivel), (xc, LIN["e"])], cor_fio)
    add(f'<text x="{xc+8}" y="{LIN["e"]+3}" font-size="0"></text>')
    # resistor 220 da coluna até coluna+2 (linha c)
    y = LIN["c"]
    add(f'<line x1="{xc}" y1="{y}" x2="{xr}" y2="{y}" stroke="#8a8a8a" stroke-width="3"/>')
    add(f'<rect x="{xc+14}" y="{y-9}" width="{xr-xc-28}" height="18" rx="7" fill="#e8d3a8" stroke="#a88a55"/>')
    for k, cb in enumerate(["#c0392b", "#c0392b", "#7b4a1e"]):
        add(f'<rect x="{xc+21+k*8}" y="{y-9}" width="4" height="18" fill="{cb}"/>')
    # LED: perna longa na coluna+2 (linha a), perna curta na fileira azul (coluna+3)
    ledx, ledy = (xr + xl) / 2, 112
    add(f'<line x1="{xr}" y1="{LIN["a"]}" x2="{ledx-5}" y2="{ledy+8}" stroke="#777" stroke-width="3"/>')
    add(f'<line x1="{xl}" y1="{TRILHO}" x2="{ledx+5}" y2="{ledy+4}" stroke="#777" stroke-width="3"/>')
    add(f'<text x="{xr-10}" y="{LIN["a"]-6}" font-size="15" font-weight="bold" fill="#c0392b">+</text>')
    add(f'<circle cx="{ledx}" cy="{ledy}" r="13" fill="{cor_led}" stroke="#555" stroke-width="2"/>')
    add(f'<rect x="{xc-18}" y="296" width="36" height="22" rx="5" fill="{cor_fio}"/>')
    add(f'<text x="{xc}" y="312" font-size="14" font-weight="bold" fill="#fff" text-anchor="middle">{pino}</text>')

# legenda
add('<rect x="1140" y="560" width="250" height="200" rx="12" fill="#ffffff" stroke="#b9c3d0"/>')
leg = [("Cada LED:", True), ("fio do pino → coluna", False), ("resistor 220 Ω", False), ("(vermelho, vermelho, marrom)", False),
       ("perna LONGA (+) no resistor", False), ("perna CURTA (−) na", False), ("fileira azul", False)]
for i, (t, b) in enumerate(leg):
    add(f'<text x="1152" y="{588+i*24}" font-size="{16 if b else 15}" font-weight="{"bold" if b else "normal"}" fill="#1e3a5f">{t}</text>')
add('<text x="720" y="845" font-size="18" fill="#1e3a5f" text-anchor="middle">Pisca com 6 LEDs: pinos 13, 12, 11, 10, 9 e A0, todos com o mesmo GND</text>')
add('</svg>')

pasta = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(pasta, "ligacao_6_leds.svg"), "w", encoding="utf-8").write("\n".join(s))
print("ok")
