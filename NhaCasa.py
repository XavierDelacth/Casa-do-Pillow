"""
RENDERIZAÇÃO DE CASA 2D COM PROFUNDIDADE - PILLOW
Projeto de Computação Gráfica - ISPTEC

RESOLUÇÃO ESCOLHIDA: 1200x800 pixels
Modificações: Telhado plano e 4 janelas apenas
"""

from PIL import Image, ImageDraw

# ==================== CONFIGURAÇÃO DE RESOLUÇÃO ====================
LARGURA = 1200
ALTURA = 800

# ==================== CORES COM PROFUNDIDADE ====================
COR_CEU = (220, 225, 200)
COR_CHAO = (200, 210, 180)
COR_GRAMA = (140, 190, 120)

# Casa - tons com profundidade
COR_PAREDE_FRENTE = (135, 150, 145)
COR_PAREDE_LATERAL = (100, 115, 110)
COR_PAREDE_ESCURA = (85, 100, 95)

# Telhado plano com profundidade
COR_TELHADO_FRENTE = (105, 110, 135)
COR_TELHADO_LATERAL = (80, 85, 105)
COR_TELHADO_TOPO = (90, 95, 115)

# Outros elementos
COR_PORTA = (60, 65, 75)
COR_JANELA = (255, 250, 210)
COR_MOLDURA = (210, 170, 90)
COR_CHAMINE_FRENTE = (115, 120, 130)
COR_CHAMINE_LATERAL = (90, 95, 105)
COR_TOPO_CHAMINE = (80, 85, 95)

# Árvores
COR_TRONCO = (100, 70, 50)
COR_FOLHAGEM = (75, 175, 95)
COR_FOLHAGEM_ESCURA = (60, 150, 75)

# Arbustos
COR_ARBUSTO = (155, 200, 135)
COR_ARBUSTO_CLARO = (175, 215, 155)

# ==================== CRIAÇÃO DA IMAGEM ====================
imagem = Image.new('RGB', (LARGURA, ALTURA), COR_CEU)
desenho = ImageDraw.Draw(imagem)

# ==================== CHÃO E GRAMA ====================
y_horizonte = int(ALTURA * 0.65)
desenho.rectangle([0, y_horizonte, LARGURA, ALTURA], fill=COR_CHAO)

y_grama = int(ALTURA * 0.70)
desenho.rectangle([0, y_grama, LARGURA, ALTURA], fill=COR_GRAMA)

# ==================== FUNÇÃO PARA DESENHAR ÁRVORE COM PROFUNDIDADE ====================
def desenhar_arvore_3d(x_centro, y_base, escala=1.0):
    """Desenha árvore com efeito de profundidade"""
    largura_tronco = int(35 * escala)
    altura_tronco = int(110 * escala)
    raio_copa = int(85 * escala)
    
    # Sombra do tronco
    desenho.rectangle([x_centro - largura_tronco//2 + 5, y_base - altura_tronco + 5,
                       x_centro + largura_tronco//2 + 5, y_base + 5],
                      fill=(80, 60, 45))
    
    # Tronco
    desenho.rectangle([x_centro - largura_tronco//2, y_base - altura_tronco,
                       x_centro + largura_tronco//2, y_base],
                      fill=COR_TRONCO)
    
    y_centro_copa = y_base - altura_tronco - raio_copa//2
    
    # Sombra da copa
    desenho.ellipse([x_centro - raio_copa + 8, y_centro_copa - raio_copa + 8,
                     x_centro + raio_copa + 8, y_centro_copa + raio_copa + 8],
                    fill=COR_FOLHAGEM_ESCURA)
    
    # Copa principal
    desenho.ellipse([x_centro - raio_copa, y_centro_copa - raio_copa,
                     x_centro + raio_copa, y_centro_copa + raio_copa],
                    fill=COR_FOLHAGEM)
    
    # Destaques para volume
    desenho.ellipse([x_centro - raio_copa//2, y_centro_copa - raio_copa + 15,
                     x_centro + raio_copa//3, y_centro_copa - raio_copa//3],
                    fill=(90, 190, 110))

# Árvores em segundo plano
desenhar_arvore_3d(int(LARGURA * 0.15), y_grama - 20, escala=1.3)
desenhar_arvore_3d(int(LARGURA * 0.85), y_grama - 20, escala=1.3)

# ==================== DIMENSÕES DA CASA COM PERSPECTIVA ====================
largura_casa_frente = int(LARGURA * 0.35)
altura_casa = int(ALTURA * 0.42)
profundidade = int(largura_casa_frente * 0.35)

x_casa = (LARGURA - largura_casa_frente) // 2 - profundidade // 2
y_casa = int(ALTURA * 0.42)

# ==================== SOMBRA DA CASA ====================
sombra_offset = 15
desenho.polygon([
    (x_casa + sombra_offset, y_casa + altura_casa + sombra_offset),
    (x_casa + largura_casa_frente + profundidade + sombra_offset, 
     y_casa + altura_casa + sombra_offset),
    (x_casa + largura_casa_frente + profundidade + sombra_offset * 2, 
     y_casa + altura_casa + sombra_offset // 2),
    (x_casa + sombra_offset * 2, y_casa + altura_casa)
], fill=(100, 120, 100, 180))

# ==================== PAREDE LATERAL (DIREITA) - PROFUNDIDADE ====================
lateral_direita = [
    (x_casa + largura_casa_frente, y_casa),
    (x_casa + largura_casa_frente + profundidade, y_casa - profundidade // 2),
    (x_casa + largura_casa_frente + profundidade, y_casa + altura_casa - profundidade // 2),
    (x_casa + largura_casa_frente, y_casa + altura_casa)
]
desenho.polygon(lateral_direita, fill=COR_PAREDE_LATERAL)

desenho.line([
    (x_casa + largura_casa_frente, y_casa),
    (x_casa + largura_casa_frente + profundidade, y_casa - profundidade // 2),
    (x_casa + largura_casa_frente + profundidade, y_casa + altura_casa - profundidade // 2),
    (x_casa + largura_casa_frente, y_casa + altura_casa)
], fill=COR_PAREDE_ESCURA, width=2)

# ==================== PAREDE FRONTAL PRINCIPAL ====================
desenho.rectangle([x_casa, y_casa, x_casa + largura_casa_frente, y_casa + altura_casa],
                  fill=COR_PAREDE_FRENTE)

# ==================== TELHADO PLANO COM PROFUNDIDADE ====================
altura_telhado = 25
y_telhado = y_casa - altura_telhado

# Topo do telhado (superfície superior)
topo_telhado = [
    (x_casa - 15, y_telhado),
    (x_casa + largura_casa_frente + 15, y_telhado),
    (x_casa + largura_casa_frente + profundidade + 25, y_telhado - profundidade // 2),
    (x_casa + profundidade - 15, y_telhado - profundidade // 2)
]
desenho.polygon(topo_telhado, fill=COR_TELHADO_TOPO)

# Lateral direita do telhado
lateral_telhado = [
    (x_casa + largura_casa_frente + 15, y_telhado),
    (x_casa + largura_casa_frente + profundidade + 25, y_telhado - profundidade // 2),
    (x_casa + largura_casa_frente + profundidade, y_casa - profundidade // 2),
    (x_casa + largura_casa_frente, y_casa)
]
desenho.polygon(lateral_telhado, fill=COR_TELHADO_LATERAL)

# Frente do telhado
frente_telhado = [
    (x_casa - 15, y_telhado),
    (x_casa + largura_casa_frente + 15, y_telhado),
    (x_casa + largura_casa_frente, y_casa),
    (x_casa, y_casa)
]
desenho.polygon(frente_telhado, fill=COR_TELHADO_FRENTE)

# ==================== CHAMINÉ COM PROFUNDIDADE ====================
largura_chamine = int(largura_casa_frente * 0.12)
altura_chamine = int(altura_casa * 0.40)
prof_chamine = int(largura_chamine * 0.6)

x_chamine = x_casa + int(largura_casa_frente * 0.75)
y_chamine = y_telhado - altura_chamine

# Lateral da chaminé
lateral_chamine = [
    (x_chamine + largura_chamine, y_chamine),
    (x_chamine + largura_chamine + prof_chamine, y_chamine - prof_chamine // 2),
    (x_chamine + largura_chamine + prof_chamine, y_telhado - prof_chamine // 2),
    (x_chamine + largura_chamine, y_telhado)
]
desenho.polygon(lateral_chamine, fill=COR_CHAMINE_LATERAL)

# Frente da chaminé
desenho.rectangle([x_chamine, y_chamine, 
                   x_chamine + largura_chamine, y_telhado],
                  fill=COR_CHAMINE_FRENTE)

# Topo da chaminé com profundidade
topo_altura = 15
# Topo superior
desenho.polygon([
    (x_chamine - 6, y_chamine - topo_altura),
    (x_chamine + largura_chamine + 6, y_chamine - topo_altura),
    (x_chamine + largura_chamine + prof_chamine + 6, 
     y_chamine - prof_chamine // 2 - topo_altura),
    (x_chamine + prof_chamine - 6, y_chamine - prof_chamine // 2 - topo_altura)
], fill=COR_TELHADO_TOPO)

# Topo lateral
desenho.polygon([
    (x_chamine + largura_chamine + 6, y_chamine - topo_altura),
    (x_chamine + largura_chamine + prof_chamine + 6, 
     y_chamine - prof_chamine // 2 - topo_altura),
    (x_chamine + largura_chamine + prof_chamine + 6, 
     y_chamine - prof_chamine // 2),
    (x_chamine + largura_chamine + 6, y_chamine)
], fill=COR_CHAMINE_LATERAL)

# Topo frente
desenho.rectangle([x_chamine - 6, y_chamine - topo_altura,
                   x_chamine + largura_chamine + 6, y_chamine],
                  fill=COR_TOPO_CHAMINE)

# ==================== PORTA ====================
largura_porta = int(largura_casa_frente * 0.18)
altura_porta = int(altura_casa * 0.45)
x_porta = x_casa + int(largura_casa_frente * 0.10)
y_porta = y_casa + altura_casa - altura_porta

# Sombra da porta
desenho.rectangle([x_porta + 3, y_porta + 3, 
                   x_porta + largura_porta + 3, y_casa + altura_casa + 3],
                  fill=(50, 55, 65))

# Porta
desenho.rectangle([x_porta, y_porta, x_porta + largura_porta, y_casa + altura_casa],
                  fill=COR_PORTA)

# Maçaneta
x_macaneta = x_porta + largura_porta - 15
y_macaneta = y_porta + altura_porta // 2
desenho.ellipse([x_macaneta - 5, y_macaneta - 5, x_macaneta + 5, y_macaneta + 5],
                fill=(200, 160, 80))

# ==================== FUNÇÃO PARA JANELAS ====================
def desenhar_janela_3d(x, y, larg, alt):
    """Desenha janela com moldura e profundidade"""
    # Sombra
    desenho.rectangle([x + 2, y + 2, x + larg + 2, y + alt + 2],
                      fill=(100, 110, 105))
    # Moldura
    desenho.rectangle([x - 5, y - 5, x + larg + 5, y + alt + 5],
                      fill=COR_MOLDURA)
    # Vidro
    desenho.rectangle([x, y, x + larg, y + alt], fill=COR_JANELA)
    # Divisórias
    x_meio = x + larg // 2
    y_meio = y + alt // 2
    desenho.line([x_meio, y, x_meio, y + alt], fill=COR_MOLDURA, width=3)
    desenho.line([x, y_meio, x + larg, y_meio], fill=COR_MOLDURA, width=3)
    # Brilho no vidro
    desenho.rectangle([x + 5, y + 5, x + larg // 2 - 5, y + alt // 2 - 5],
                      fill=(255, 255, 230))

# ==================== 4 JANELAS ====================
largura_janela = int(largura_casa_frente * 0.15)
altura_janela = int(altura_casa * 0.20)

# Janela superior esquerda
x_jan1 = x_casa + int(largura_casa_frente * 0.12)
y_jan1 = y_casa + int(altura_casa * 0.15)
desenhar_janela_3d(x_jan1, y_jan1, largura_janela, altura_janela)

# Janela superior direita
x_jan2 = x_casa + int(largura_casa_frente * 0.60)
y_jan2 = y_casa + int(altura_casa * 0.15)
desenhar_janela_3d(x_jan2, y_jan2, largura_janela, altura_janela)

# Janela inferior esquerda (ao lado da porta)
x_jan3 = x_porta + largura_porta + int(largura_casa_frente * 0.08)
y_jan3 = y_casa + int(altura_casa * 0.52)
desenhar_janela_3d(x_jan3, y_jan3, largura_janela, altura_janela)

# Janela inferior direita
x_jan4 = x_casa + int(largura_casa_frente * 0.62)
y_jan4 = y_casa + int(altura_casa * 0.52)
desenhar_janela_3d(x_jan4, y_jan4, largura_janela, altura_janela)

# ==================== ARBUSTOS COM PROFUNDIDADE ====================
def desenhar_arbusto_3d(x, y, largura, altura):
    """Desenha arbusto com sombra e volume"""
    # Sombra
    desenho.ellipse([x - largura//2 + 5, y - altura + 5,
                     x + largura//2 + 5, y + 5],
                    fill=(110, 140, 100))
    # Arbusto escuro (fundo)
    desenho.ellipse([x - largura//2, y - altura,
                     x + largura//2, y],
                    fill=COR_ARBUSTO)
    # Arbusto claro (destaque)
    desenho.ellipse([x - largura//3, y - altura + 10,
                     x + largura//3, y - 10],
                    fill=COR_ARBUSTO_CLARO)

# Arbustos na frente
desenhar_arbusto_3d(x_casa - 45, y_casa + altura_casa, 70, 60)
desenhar_arbusto_3d(x_casa + largura_casa_frente + profundidade + 50, 
                    y_casa + altura_casa - 15, 80, 65)

# ==================== SALVAR ====================
imagem.save('casa_renderizada1.png')
print("✓ Casa 3D renderizada com sucesso!")
print(f"✓ Resolução: {LARGURA}x{ALTURA}px")
print(f"✓ Telhado: Plano com profundidade")
print(f"✓ Total de janelas: 4")
print(f"✓ Chaminé: Alinhada com telhado plano")