# Desenha a fiação da árvore de Natal com cabo de rede (8 fios) em SVG
import os
W, H = 1600, 1040
s = []; add = s.append
add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif">')
add(f'<rect width="{W}" height="{H}" fill="#f0f4f8"/>')

COR = {"laranja": "#f39c12", "verde": "#27ae60", "azul": "#2563eb", "marrom": "#8b4513"}
def fio(pts, cor, larg=5):
    d = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    if cor.startswith("branco-"):
        base = COR[cor[7:]]
        add(f'<polyline points="{d}" fill="none" stroke="#ffffff" stroke-width="{larg+2}" stroke-linejoin="round" stroke-linecap="round"/>')
        add(f'<polyline points="{d}" fill="none" stroke="{base}" stroke-width="{larg-1}" stroke-dasharray="7 7" stroke-linejoin="round"/>')
        add(f'<polyline points="{d}" fill="none" stroke="#9aa5b4" stroke-width="1" stroke-opacity="0.6" stroke-linejoin="round" transform="translate(0,0)"/>')
    else:
        add(f'<polyline points="{d}" fill="none" stroke="{COR[cor]}" stroke-width="{larg}" stroke-linejoin="round" stroke-linecap="round"/>')

# canais: (pino, cor do fio, peça, x, y do LED, cor do LED)
CANAIS = [
    ("13", "azul",           "A", 175, 360, "#ef4444"),
    ("12", "branco-verde",   "B", 450, 520, "#22c55e"),
    ("11", "verde",          "A", 150, 520, "#facc15"),
    ("10", "branco-laranja", "B", 490, 680, "#3b82f6"),
    ("9",  "laranja",        "A", 110, 680, "#f8fafc"),
    ("6",  "marrom",         "B", 425, 150, "#facc15"),   # estrela
    ("A0", "branco-azul",    "B", 425, 360, "#ef4444"),
]
NOME = {"laranja": "laranja", "branco-laranja": "branco-laranja", "verde": "verde", "branco-verde": "branco-verde",
        "azul": "azul", "branco-azul": "branco-azul", "marrom": "marrom", "branco-marrom": "branco-marrom"}

# ---------- árvore ----------
add('<text x="300" y="40" font-size="24" font-weight="bold" fill="#1e3a5f" text-anchor="middle">NA ÁRVORE</text>')
add('<text x="300" y="66" font-size="15" fill="#52637a" text-anchor="middle">fios SOLDADOS nas pernas dos LEDs + termo-retrátil</text>')
add('<polygon points="175,170 60,760 290,760" fill="#bfe3c4" stroke="#2f7a3b" stroke-width="3"/>')
add('<polygon points="425,170 310,760 540,760" fill="#bfe3c4" stroke="#2f7a3b" stroke-width="3"/>')
add('<text x="232" y="745" font-size="18" font-weight="bold" fill="#2f7a3b" text-anchor="middle">peça A</text>')
add('<text x="368" y="745" font-size="18" font-weight="bold" fill="#2f7a3b" text-anchor="middle">peça B</text>')
BUNDLE = (300, 860)

# GND em anel (branco-marrom) ligando as pernas curtas
fio([(157, 374), (132, 534), (92, 694), (92, 820), BUNDLE], "branco-marrom", 4)
fio([(443, 164), (443, 374), (468, 534), (508, 694), (508, 820), BUNDLE], "branco-marrom", 4)

for pino, cor, peca, x, y, cled in CANAIS:
    xw = 405 if pino == "6" else x
    fio([(xw, y + 2), (xw, 820), BUNDLE], cor, 5)
for pino, cor, peca, x, y, cled in CANAIS:
    if pino == "6":
        pts = " ".join(f"{425 + r * __import__('math').cos(a):.0f},{150 + r * __import__('math').sin(a):.0f}"
                       for a, r in [(-1.5708 + k * 0.6283, 26 if k % 2 == 0 else 11) for k in range(10)])
        add(f'<polygon points="{pts}" fill="#fde047" stroke="#b45309" stroke-width="2"/>')
        add(f'<text x="470" y="132" font-size="15" font-weight="bold" fill="#1e3a5f">estrela · pino 6</text>')
        add(f'<text x="470" y="152" font-size="13" fill="#52637a">fio marrom</text>')
    else:
        add(f'<circle cx="{x}" cy="{y}" r="13" fill="{cled}" stroke="#444" stroke-width="2"/>')
        lado = -1 if peca == "A" else 1
        tx = x + lado * 22 if peca == "B" else x + 22
        add(f'<rect x="{x + 18}" y="{y - 30}" width="{34 if len(pino) > 1 else 26}" height="20" rx="5" fill="#1e3a5f"/>')
        add(f'<text x="{x + 18 + (17 if len(pino) > 1 else 13)}" y="{y - 15}" font-size="13" font-weight="bold" fill="#fff" text-anchor="middle">{pino}</text>')
add('<text x="322" y="900" font-size="14" fill="#52637a">todos os fios se juntam aqui</text>')
add('<text x="322" y="918" font-size="14" fill="#52637a">e descem pelo meio da engrenagem</text>')
add('<text x="20" y="905" font-size="13" fill="#7a4a1e">GND em anel: um fio só</text>')
add('<text x="20" y="921" font-size="13" fill="#7a4a1e">passando nas pernas curtas</text>')

# ---------- cabo de rede (capa cinza) ----------
add(f'<polyline points="{BUNDLE[0]},{BUNDLE[1]} 300,955 612,955 612,36 650,36" fill="none" stroke="#6b7280" stroke-width="22" stroke-linejoin="round" stroke-linecap="round"/>')
add('<text x="640" y="520" font-size="17" font-weight="bold" fill="#374151" transform="rotate(-90 640 520)" text-anchor="middle">CABO DE REDE (8 fios juntos) · uns 60 cm com folga</text>')
add('<text x="455" y="990" font-size="14" fill="#374151" text-anchor="middle">prenda o cabo embaixo da tampa com abraçadeira: folga só no trecho que gira</text>')

# ---------- protoboard ----------
PX = lambda col: 690 + (col - 1) * 26
LIN = {"a": 110, "b": 140, "c": 170, "d": 200, "e": 230}
TRILHO = 280
add('<rect x="670" y="62" width="900" height="240" rx="12" fill="#ffffff" stroke="#b9c3d0" stroke-width="2"/>')
add(f'<line x1="680" y1="{TRILHO+16}" x2="1560" y2="{TRILHO+16}" stroke="#2563eb" stroke-width="3"/>')
add(f'<text x="1560" y="{TRILHO+40}" font-size="14" fill="#2563eb" text-anchor="end">fileira azul (−) = GND</text>')
for col in range(1, 34):
    add(f'<rect x="{PX(col)-3}" y="{TRILHO-3}" width="7" height="7" fill="#9aa5b4"/>')
    for y in LIN.values():
        add(f'<rect x="{PX(col)-3}" y="{y-3}" width="7" height="7" fill="#c9d1dc"/>')
for l, y in LIN.items():
    add(f'<text x="680" y="{y+4}" font-size="12" fill="#7a8696" text-anchor="middle">{l}</text>')

# Arduino
add('<rect x="760" y="600" width="740" height="290" rx="16" fill="#0f7a8a" stroke="#0b5b67" stroke-width="3"/>')
add('<text x="1130" y="770" font-size="30" font-weight="bold" fill="#fff" text-anchor="middle">ARDUINO UNO</text>')
add('<text x="1130" y="800" font-size="16" fill="#d6f3f6" text-anchor="middle">resistores 220 Ω ficam na protoboard, perto da placa</text>')
cima = ["AREF", "GND", "13", "12", "11", "10", "9", "8", "", "7", "6", "5", "4", "3", "2", "1", "0"]
px = {}; x = 820
usados = {"GND", "13", "12", "11", "10", "9", "6"}
for nome in cima:
    if nome:
        u = nome in usados
        add(f'<rect x="{x-9}" y="611" width="18" height="18" fill="{"#f5a623" if u else "#1b2a3d"}" stroke="#0b1520"/>')
        add(f'<text x="{x}" y="650" font-size="13" font-weight="{"bold" if u else "normal"}" fill="#fff" text-anchor="middle">{nome}</text>')
        px[nome] = x
    x += 34
baixo = ["IORF", "RST", "3V3", "5V", "GND", "GND", "VIN", "", "A0", "A1", "A2", "A3", "A4", "A5"]
x = 960
for nome in baixo:
    if nome:
        u = nome == "A0"
        add(f'<rect x="{x-9}" y="851" width="18" height="18" fill="{"#f5a623" if u else "#1b2a3d"}" stroke="#0b1520"/>')
        add(f'<text x="{x}" y="842" font-size="12" font-weight="{"bold" if u else "normal"}" fill="#fff" text-anchor="middle">{nome}</text>')
        px["b" + nome] = x
    x += 34

# GND da placa até a fileira azul (por fora, à esquerda)
add(f'<polyline points="{px["GND"]},620 {px["GND"]},590 668,590 668,{TRILHO} {PX(1)},{TRILHO}" fill="none" stroke="#111" stroke-width="5" stroke-linejoin="round"/>')

NIVEL = {"13": 560, "12": 540, "11": 520, "10": 440, "9": 460, "6": 480, "A0": 330}
for k, (pino, cor, peca, *_r) in enumerate(CANAIS):
    c = 2 + 4 * k
    xc, xr = PX(c), PX(c + 2)
    # jumper do Arduino (cinza) até a linha e da coluna c
    if pino == "A0":
        pts = [(px["bA0"], 860), (px["bA0"], 935), (1585, 935), (1585, NIVEL[pino]), (xc, NIVEL[pino]), (xc, LIN["e"])]
    else:
        pts = [(px[pino], 620), (px[pino], NIVEL[pino]), (xc, NIVEL[pino]), (xc, LIN["e"])]
    add('<polyline points="' + " ".join(f"{a},{b}" for a, b in pts) + '" fill="none" stroke="#475569" stroke-width="4" stroke-linejoin="round"/>')
    add(f'<rect x="{xc-17}" y="{LIN["e"]+18}" width="34" height="20" rx="5" fill="#475569"/>')
    add(f'<text x="{xc}" y="{LIN["e"]+33}" font-size="13" font-weight="bold" fill="#fff" text-anchor="middle">{pino}</text>')
    # resistor 220 da coluna c até c+2 (linha c)
    y = LIN["c"]
    add(f'<line x1="{xc}" y1="{y}" x2="{xr}" y2="{y}" stroke="#8a8a8a" stroke-width="3"/>')
    add(f'<rect x="{xc+9}" y="{y-8}" width="{xr-xc-18}" height="16" rx="6" fill="#e8d3a8" stroke="#a88a55"/>')
    for j, cb in enumerate(["#c0392b", "#c0392b", "#7b4a1e"]):
        add(f'<rect x="{xc+14+j*7}" y="{y-8}" width="3" height="16" fill="{cb}"/>')
    # fio do cabo de rede chegando de cima na linha a da coluna c+2
    yh = 50 - k * 4
    fio([(650, 36), (660, yh), (xr, yh), (xr, LIN["a"])], cor, 4)
# GND do cabo (branco-marrom) até a fileira azul, na coluna 32
fio([(650, 36), (660, 22), (PX(32), 22), (PX(32), TRILHO)], "branco-marrom", 4)
add(f'<text x="{PX(32)-8}" y="{TRILHO-30}" font-size="12" fill="#7a4a1e" text-anchor="end">branco-marrom = GND</text>')

# tabela de cores
add('<rect x="1310" y="352" width="265" height="240" rx="10" fill="#ffffff" stroke="#b9c3d0"/>')
add('<text x="1322" y="378" font-size="16" font-weight="bold" fill="#1e3a5f">Cor do fio → pino</text>')
linhas = [("laranja", "9 (baixo, A)"), ("branco-laranja", "10 (baixo, B)"), ("verde", "11"), ("branco-verde", "12"),
          ("azul", "13"), ("branco-azul", "A0"), ("marrom", "6 (estrela)"), ("branco-marrom", "GND")]
for i, (cor, txt) in enumerate(linhas):
    yy = 402 + i * 24
    fio([(1322, yy - 5), (1355, yy - 5)], cor, 6)
    add(f'<text x="1363" y="{yy}" font-size="14" fill="#1e3a5f">{NOME[cor]}: {txt}</text>')

add('<text x="800" y="1028" font-size="16" fill="#1e3a5f" text-anchor="middle">Arduino → resistor 220 Ω → fio do cabo de rede → perna LONGA do LED · perna curta → GND (branco-marrom)</text>')
add('</svg>')
pasta = os.path.dirname(os.path.abspath(__file__))
open(os.path.join(pasta, "fiacao_arvore_cabo_rede.svg"), "w", encoding="utf-8").write("\n".join(s))
print("ok")
