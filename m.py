"""
RENDERIZAÇÃO DE CASA 2D COM PROFUNDIDADE (3D SIMULADO)
Projeto de Computação Gráfica – ISPTEC
Autor: Henrique Delacth
Tecnologia: Python + Pillow
"""

from PIL import Image, ImageDraw

# ================= CONFIGURAÇÃO =================
LARGURA, ALTURA = 1200, 800
imagem = Image.new("RGB", (LARGURA, ALTURA), (220, 225, 200))
d = ImageDraw.Draw(imagem)

# ================= CORES =================
COR_GRAMA = (140, 190, 120)
COR_CHAO = (200, 210, 180)

PAREDE_FRENTE = (135, 150, 145)
PAREDE_LATERAL = (100, 115, 110)
PAREDE_SOMBRA = (85, 100, 95)

TELHADO_TOPO = (90, 95, 115)
TELHADO_FRENTE = (105, 110, 135)
TELHADO_LATERAL = (80, 85, 105)

PORTA = (60, 65, 75)
JANELA = (255, 250, 210)
MOLDURA = (210, 170, 90)

# ================= CENÁRIO =================
horizonte = int(ALTURA * 0.65)
d.rectangle([0, horizonte, LARGURA, ALTURA], fill=COR_CHAO)
d.rectangle([0, horizonte + 40, LARGURA, ALTURA], fill=COR_GRAMA)

# ================= DIMENSÕES DA CASA =================
largura = 420
altura = 330
prof = 150

x = (LARGURA - largura) // 2 - prof // 2
y = int(ALTURA * 0.42)

# ================= SOMBRA =================
d.polygon([
    (x + 30, y + altura + 20),
    (x + largura + prof + 60, y + altura + 20),
    (x + largura + prof + 90, y + altura),
    (x + 60, y + altura)
], fill=(110, 130, 110))

# ================= PAREDE LATERAL =================
d.polygon([
    (x + largura, y),
    (x + largura + prof, y - prof // 2),
    (x + largura + prof, y + altura - prof // 2),
    (x + largura, y + altura)
], fill=PAREDE_LATERAL)

# ================= PAREDE FRONTAL =================
d.rectangle([x, y, x + largura, y + altura], fill=PAREDE_FRENTE)

# ================= TELHADO =================
d.polygon([
    (x - 15, y - 25),
    (x + largura + 15, y - 25),
    (x + largura + prof + 25, y - prof // 2 - 25),
    (x + prof - 15, y - prof // 2 - 25)
], fill=TELHADO_TOPO)

d.polygon([
    (x + largura, y),
    (x + largura + prof, y - prof // 2),
    (x + largura + prof + 25, y - prof // 2 - 25),
    (x + largura + 15, y - 25)
], fill=TELHADO_LATERAL)

d.polygon([
    (x - 15, y - 25),
    (x + largura + 15, y - 25),
    (x + largura, y),
    (x, y)
], fill=TELHADO_FRENTE)

# ================= PORTA =================
porta_l = 80
porta_a = 160
px = x + 60
py = y + altura - porta_a

d.rectangle([px + 4, py + 4, px + porta_l + 4, y + altura + 4], fill=(50, 55, 65))
d.rectangle([px, py, px + porta_l, y + altura], fill=PORTA)
d.ellipse([px + porta_l - 18, py + porta_a // 2 - 4,
           px + porta_l - 10, py + porta_a // 2 + 4], fill=(200, 160, 80))

# ================= FUNÇÃO JANELA =================
def janela(xj, yj, w, h):
    d.rectangle([xj + 2, yj + 2, xj + w + 2, yj + h + 2], fill=(120, 130, 125))
    d.rectangle([xj - 4, yj - 4, xj + w + 4, yj + h + 4], fill=MOLDURA)
    d.rectangle([xj, yj, xj + w, yj + h], fill=JANELA)
    d.line([xj + w//2, yj, xj + w//2, yj + h], fill=MOLDURA, width=3)
    d.line([xj, yj + h//2, xj + w, yj + h//2], fill=MOLDURA, width=3)

# ================= JANELAS =================
jw, jh = 70, 65
janela(x + 80, y + 60, jw, jh)
janela(x + 260, y + 60, jw, jh)
janela(x + 170, y + 200, jw, jh)
janela(x + 300, y + 200, jw, jh)

# ================= SALVAR =================
imagem.save("casa_3d_python.png")
print("✔ Casa renderizada com profundidade (3D simulado)")
