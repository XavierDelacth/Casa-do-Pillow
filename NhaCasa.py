"""
RENDERIZAÇÃO DE CASA 2D COM PROFUNDIDADE - PILLOW
Projeto de Computação Gráfica - ISPTEC

RESOLUÇÃO ESCOLHIDA: 1200x800 pixels
Justificativa: Resolução adequada para visualização clara em monitores modernos,
oferecendo boa proporção (3:2) que permite composição equilibrada com efeito de profundidade.

TÉCNICAS DE PROFUNDIDADE:
- Perspectiva isométrica simulada
- Sombras em múltiplas camadas
- Sobreposição de elementos
- Gradientes e tons mais escuros para laterais
- Elementos em diferentes planos (fundo, meio, frente)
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
COR_PAREDE_FRENTE = (135, 150, 145)      # Tom mais claro (frente)
COR_PAREDE_LATERAL = (100, 115, 110)     # Tom mais escuro (lateral)
COR_PAREDE_ESCURA = (85, 100, 95)        # Sombra

# Telhado com profundidade
COR_TELHADO_FRENTE = (105, 110, 135)     # Tom mais claro
COR_TELHADO_LATERAL = (80, 85, 105)      # Tom mais escuro
COR_TELHADO_SOMBRA = (65, 70, 90)        # Sombra do telhado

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
largura_casa_frente = int(LARGURA * 0.30)
altura_casa = int(ALTURA * 0.38)
profundidade = int(largura_casa_frente * 0.35)  # Profundidade lateral visível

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
# Esta parede dá o efeito 3D
lateral_direita = [
    (x_casa + largura_casa_frente, y_casa),
    (x_casa + largura_casa_frente + profundidade, y_casa - profundidade // 2),
    (x_casa + largura_casa_frente + profundidade, y_casa + altura_casa - profundidade // 2),
    (x_casa + largura_casa_frente, y_casa + altura_casa)
]
desenho.polygon(lateral_direita, fill=COR_PAREDE_LATERAL)

# Borda da lateral para definição
desenho.line([
    (x_casa + largura_casa_frente, y_casa),
    (x_casa + largura_casa_frente + profundidade, y_casa - profundidade // 2),
    (x_casa + largura_casa_frente + profundidade, y_casa + altura_casa - profundidade // 2),
    (x_casa + largura_casa_frente, y_casa + altura_casa)
], fill=COR_PAREDE_ESCURA, width=2)

# ==================== PAREDE FRONTAL PRINCIPAL ====================
desenho.rectangle([x_casa, y_casa, x_casa + largura_casa_frente, y_casa + altura_casa],
                  fill=COR_PAREDE_FRENTE)

# ==================== SALIÊNCIA DO ANDAR SUPERIOR ====================
largura_saliencia = int(largura_casa_frente * 0.48)
altura_saliencia = int(altura_casa * 0.42)
prof_saliencia = int(profundidade * 1.2)

x_saliencia = x_casa + int(largura_casa_frente * 0.48)
y_saliencia = y_casa + int(altura_casa * 0.12)

# Lateral da saliência (profundidade)
lateral_saliencia = [
    (x_saliencia + largura_saliencia, y_saliencia),
    (x_saliencia + largura_saliencia + prof_saliencia, y_saliencia - prof_saliencia // 2),
    (x_saliencia + largura_saliencia + prof_saliencia, 
     y_saliencia + altura_saliencia - prof_saliencia // 2),
    (x_saliencia + largura_saliencia, y_saliencia + altura_saliencia)
]
desenho.polygon(lateral_saliencia, fill=COR_PAREDE_LATERAL)

# Frente da saliência
desenho.rectangle([x_saliencia, y_saliencia, 
                   x_saliencia + largura_saliencia, y_saliencia + altura_saliencia],
                  fill=COR_PAREDE_FRENTE)

# Borda da saliência
desenho.line([
    (x_saliencia + largura_saliencia, y_saliencia),
    (x_saliencia + largura_saliencia + prof_saliencia, y_saliencia - prof_saliencia // 2),
    (x_saliencia + largura_saliencia + prof_saliencia, 
     y_saliencia + altura_saliencia - prof_saliencia // 2),
    (x_saliencia + largura_saliencia, y_saliencia + altura_saliencia)
], fill=COR_PAREDE_ESCURA, width=2)

# ==================== TELHADO PRINCIPAL COM PROFUNDIDADE ====================
altura_telhado = int(altura_casa * 0.28)
y_topo_telhado = y_casa - altura_telhado

# Lado lateral do telhado (escuro)
telhado_lateral = [
    (x_casa + largura_casa_frente, y_casa + 5),
    (x_casa + largura_casa_frente + profundidade, y_casa - profundidade // 2 + 5),
    (x_casa + largura_casa_frente + profundidade + 35, y_topo_telhado - profundidade // 2 + 25),
    (x_casa + largura_casa_frente + 35, y_topo_telhado + 25)
]
desenho.polygon(telhado_lateral, fill=COR_TELHADO_LATERAL)

# Frente do telhado (mais clara)
telhado_frente = [
    (x_casa - 25, y_casa + 5),
    (x_casa + int(largura_casa_frente * 0.35), y_topo_telhado),
    (x_casa + largura_casa_frente + 35, y_topo_telhado + 25),
    (x_casa + largura_casa_frente, y_casa + 5)
]
desenho.polygon(telhado_frente, fill=COR_TELHADO_FRENTE)

# Sombra do telhado
desenho.polygon([
    (x_casa - 25, y_casa + 5),
    (x_casa + int(largura_casa_frente * 0.15), y_topo_telhado + 15),
    (x_casa + int(largura_casa_frente * 0.35), y_topo_telhado)
], fill=COR_TELHADO_SOMBRA)

# ==================== TELHADO DA SALIÊNCIA ====================
altura_telhado_sal = int(altura_saliencia * 0.45)

# Lateral do telhado da saliência
telhado_sal_lateral = [
    (x_saliencia + largura_saliencia, y_saliencia + 3),
    (x_saliencia + largura_saliencia + prof_saliencia, 
     y_saliencia - prof_saliencia // 2 + 3),
    (x_saliencia + largura_saliencia + prof_saliencia + 20, 
     y_saliencia - altura_telhado_sal - prof_saliencia // 2 + 5),
    (x_saliencia + largura_saliencia + 20, y_saliencia - altura_telhado_sal + 5)
]
desenho.polygon(telhado_sal_lateral, fill=COR_TELHADO_LATERAL)

# Frente do telhado da saliência
telhado_sal_frente = [
    (x_saliencia - 18, y_saliencia + 3),
    (x_saliencia + largura_saliencia // 2, y_saliencia - altura_telhado_sal),
    (x_saliencia + largura_saliencia + 20, y_saliencia - altura_telhado_sal + 5),
    (x_saliencia + largura_saliencia, y_saliencia + 3)
]
desenho.polygon(telhado_sal_frente, fill=COR_TELHADO_FRENTE)

# ==================== CHAMINÉ COM PROFUNDIDADE ====================
largura_chamine = int(largura_casa_frente * 0.10)
altura_chamine = int(altura_casa * 0.32)
prof_chamine = int(largura_chamine * 0.6)

x_chamine = x_casa + int(largura_casa_frente * 0.20)
y_chamine = y_topo_telhado - altura_chamine // 2

# Lateral da chaminé
lateral_chamine = [
    (x_chamine + largura_chamine, y_chamine),
    (x_chamine + largura_chamine + prof_chamine, y_chamine - prof_chamine // 2),
    (x_chamine + largura_chamine + prof_chamine, y_chamine + altura_chamine - prof_chamine // 2),
    (x_chamine + largura_chamine, y_chamine + altura_chamine)
]
desenho.polygon(lateral_chamine, fill=COR_CHAMINE_LATERAL)

# Frente da chaminé
desenho.rectangle([x_chamine, y_chamine, 
                   x_chamine + largura_chamine, y_chamine + altura_chamine],
                  fill=COR_CHAMINE_FRENTE)

# Topo da chaminé com profundidade
topo_altura = 12
# Topo lateral
desenho.polygon([
    (x_chamine + largura_chamine - 6, y_chamine - topo_altura),
    (x_chamine + largura_chamine + prof_chamine + 6, 
     y_chamine - prof_chamine // 2 - topo_altura),
    (x_chamine + largura_chamine + prof_chamine + 6, 
     y_chamine - prof_chamine // 2),
    (x_chamine + largura_chamine - 6, y_chamine)
], fill=COR_CHAMINE_LATERAL)

# Topo frente
desenho.rectangle([x_chamine - 6, y_chamine - topo_altura,
                   x_chamine + largura_chamine - 6, y_chamine],
                  fill=COR_TOPO_CHAMINE)

# Topo superior
desenho.polygon([
    (x_chamine - 6, y_chamine - topo_altura),
    (x_chamine + largura_chamine - 6, y_chamine - topo_altura),
    (x_chamine + largura_chamine + prof_chamine + 6, 
     y_chamine - prof_chamine // 2 - topo_altura),
    (x_chamine + prof_chamine - 6, y_chamine - prof_chamine // 2 - topo_altura)
], fill=(100, 105, 115))

# ==================== PORTA ====================
largura_porta = int(largura_casa_frente * 0.16)
altura_porta = int(altura_casa * 0.38)
x_porta = x_casa + int(largura_casa_frente * 0.28)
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

# ==================== JANELAS DO TÉRREO ====================
largura_janela = int(largura_casa_frente * 0.13)
altura_janela = int(altura_casa * 0.22)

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

# Janela esquerda
x_jan_esq = x_casa + int(largura_casa_frente * 0.08)
y_jan = y_casa + int(altura_casa * 0.48)
desenhar_janela_3d(x_jan_esq, y_jan, largura_janela, altura_janela)

# Janela direita
x_jan_dir = x_porta + largura_porta + int(largura_casa_frente * 0.08)
desenhar_janela_3d(x_jan_dir, y_jan, largura_janela, altura_janela)

# ==================== JANELA SUPERIOR ESQUERDA ====================
larg_jan_sup = int(largura_janela * 0.75)
alt_jan_sup = int(altura_janela * 0.85)
x_jan_sup = x_casa + int(largura_casa_frente * 0.10)
y_jan_sup = y_casa + int(altura_casa * 0.18)
desenhar_janela_3d(x_jan_sup, y_jan_sup, larg_jan_sup, alt_jan_sup)

# ==================== JANELAS DA SALIÊNCIA (3 PAINÉIS) ====================
margem = int(largura_saliencia * 0.08)
larg_painel = int((largura_saliencia - 4 * margem) / 3)
alt_painel = int(altura_saliencia * 0.42)
y_painel = y_saliencia + int(altura_saliencia * 0.28)

for i in range(3):
    x_painel = x_saliencia + margem + i * (larg_painel + margem)
    desenhar_janela_3d(x_painel, y_painel, larg_painel, alt_painel)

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
imagem.save('casa_renderizada.png')
print("✓ Casa 3D renderizada com sucesso!")
print(f"✓ Resolução: {LARGURA}x{ALTURA}px")
print(f"✓ Profundidade lateral: {profundidade}px")
print(f"✓ Efeitos aplicados: perspectiva isométrica, sombras, sobreposição")