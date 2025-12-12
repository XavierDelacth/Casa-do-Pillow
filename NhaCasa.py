"""
================================================================================
EXERCÍCIO: RENDERIZAÇÃO DE UMA CASA
Disciplina: Computação Gráfica
Autor: [Seu Nome]
Data: 11/12/2025
================================================================================

RELATÓRIO TÉCNICO:

1. RESOLUÇÃO DA IMAGEM:
   - Dimensões escolhidas: 800x600 pixels
   - Justificativa:
     * Proporção 4:3 (padrão tradicional, equilibrado)
     * 800x600 oferece boa clareza visual sem exigir muito processamento
     * Permite desenho detalhado dos elementos da casa
     * Resolução suficiente para visualização em tela e impressão básica

2. SISTEMA DE COORDENADAS (PROJEÇÃO):
   - Pillow usa sistema de coordenadas 2D cartesiano modificado:
     * Origem (0,0) no canto superior esquerdo
     * Eixo X cresce para a direita
     * Eixo Y cresce para BAIXO (invertido do cartesiano tradicional)
   - Influência na renderização:
     * Todos os cálculos Y devem considerar a inversão
     * Facilita posicionamento de elementos na tela
     * Sistema intuitivo para interfaces gráficas

3. GEOMETRIA E PROPORÇÕES:
   - Casa ocupa aproximadamente 50% da largura da tela (400px)
   - Casa ocupa aproximadamente 60% da altura útil (360px)
   - Centralizada horizontalmente: margens de 200px de cada lado
   - Proporções dos elementos mantêm harmonia visual:
     * Telhado: 30% da altura total da casa
     * Paredes: 55% da altura total
     * Base/fundação: 15% da altura total
     
================================================================================
"""

from PIL import Image, ImageDraw

# ==============================================================================
# CONFIGURAÇÃO DA RESOLUÇÃO
# ==============================================================================

# Definição da resolução da imagem (largura x altura)
WIDTH = 800   # Largura em pixels
HEIGHT = 600  # Altura em pixels

# Criar imagem com fundo bege claro (céu/ambiente)
img = Image.new('RGB', (WIDTH, HEIGHT), '#F5EFD8')
draw = ImageDraw.Draw(img)

# ==============================================================================
# DEFINIÇÃO DAS DIMENSÕES DA CASA (GEOMETRIA)
# ==============================================================================

# Cálculo das dimensões principais baseadas na resolução
# A casa ocupará 50% da largura da tela
HOUSE_WIDTH = WIDTH * 0.5  # 400 pixels
HOUSE_BODY_HEIGHT = HEIGHT * 0.35  # 210 pixels

# Centralização horizontal da casa
# Cálculo: (largura_total - largura_casa) / 2
HOUSE_LEFT = (WIDTH - HOUSE_WIDTH) / 2  # 200 pixels
HOUSE_RIGHT = HOUSE_LEFT + HOUSE_WIDTH   # 600 pixels

# Posicionamento vertical
# Casa termina a 85% da altura da tela
HOUSE_BOTTOM = HEIGHT * 0.85  # 510 pixels (base da casa)
HOUSE_TOP = HOUSE_BOTTOM - HOUSE_BODY_HEIGHT  # 300 pixels

# ==============================================================================
# RENDERIZAÇÃO DO CHÃO/BASE
# ==============================================================================

# Desenhar chão (bege esverdeado)
# Ocupa os últimos 15% da altura da imagem
ground_top = HEIGHT * 0.85
draw.rectangle(
    [0, ground_top, WIDTH, HEIGHT],
    fill='#D4D1B8',
    outline=None
)

# ==============================================================================
# RENDERIZAÇÃO DO TELHADO
# ==============================================================================

# Cálculo do telhado triangular
# Altura do telhado: 25% da altura do corpo da casa
ROOF_HEIGHT = HOUSE_BODY_HEIGHT * 0.65  # 136 pixels
ROOF_PEAK_X = (HOUSE_LEFT + HOUSE_RIGHT) / 2  # Centro horizontal: 400 pixels
ROOF_PEAK_Y = HOUSE_TOP - ROOF_HEIGHT  # Pico do telhado

# Extensão do telhado além das paredes (15 pixels de cada lado)
ROOF_OVERHANG = 15

# Desenhar telhado como polígono triangular
draw.polygon(
    [
        (HOUSE_LEFT - ROOF_OVERHANG, HOUSE_TOP),  # Canto inferior esquerdo
        (ROOF_PEAK_X, ROOF_PEAK_Y),                # Pico do telhado
        (HOUSE_RIGHT + ROOF_OVERHANG, HOUSE_TOP)  # Canto inferior direito
    ],
    fill='#6B6B5D',
    outline='#3D3D36'
)

# Contorno do telhado (linhas mais grossas para destaque)
draw.line(
    [HOUSE_LEFT - ROOF_OVERHANG, HOUSE_TOP, ROOF_PEAK_X, ROOF_PEAK_Y],
    fill='#2D2D26',
    width=3
)
draw.line(
    [ROOF_PEAK_X, ROOF_PEAK_Y, HOUSE_RIGHT + ROOF_OVERHANG, HOUSE_TOP],
    fill='#2D2D26',
    width=3
)

# ==============================================================================
# RENDERIZAÇÃO DO CORPO DA CASA (PAREDES)
# ==============================================================================

# Corpo principal da casa (verde acinzentado - textura de madeira)
draw.rectangle(
    [HOUSE_LEFT, HOUSE_TOP, HOUSE_RIGHT, HOUSE_BOTTOM],
    fill='#A8B5A0',
    outline='#3D3D36',
    width=2
)

# Textura de madeira: linhas verticais espaçadas regularmente
# Espaçamento: 8 pixels entre cada linha
line_spacing = 8
for x in range(int(HOUSE_LEFT + 4), int(HOUSE_RIGHT), line_spacing):
    draw.line(
        [x, HOUSE_TOP, x, HOUSE_BOTTOM],
        fill='#95A28D',
        width=1
    )

# ==============================================================================
# RENDERIZAÇÃO DA JANELA DO SÓTÃO (CIRCULAR)
# ==============================================================================

# Janela circular no sótão - centralizada no triângulo do telhado
ATTIC_WINDOW_RADIUS = 15
ATTIC_WINDOW_X = ROOF_PEAK_X  # Centralizada
ATTIC_WINDOW_Y = HOUSE_TOP - (ROOF_HEIGHT * 0.5)  # Meio do telhado

# Desenhar círculo
draw.ellipse(
    [
        ATTIC_WINDOW_X - ATTIC_WINDOW_RADIUS,
        ATTIC_WINDOW_Y - ATTIC_WINDOW_RADIUS,
        ATTIC_WINDOW_X + ATTIC_WINDOW_RADIUS,
        ATTIC_WINDOW_Y + ATTIC_WINDOW_RADIUS
    ],
    fill='#E8DCC0',
    outline='#3D3D36',
    width=2
)

# Cruz divisória na janela circular
draw.line(
    [ATTIC_WINDOW_X - ATTIC_WINDOW_RADIUS, ATTIC_WINDOW_Y,
     ATTIC_WINDOW_X + ATTIC_WINDOW_RADIUS, ATTIC_WINDOW_Y],
    fill='#3D3D36',
    width=2
)
draw.line(
    [ATTIC_WINDOW_X, ATTIC_WINDOW_Y - ATTIC_WINDOW_RADIUS,
     ATTIC_WINDOW_X, ATTIC_WINDOW_Y + ATTIC_WINDOW_RADIUS],
    fill='#3D3D36',
    width=2
)

# ==============================================================================
# RENDERIZAÇÃO DAS JANELAS LATERAIS (RETANGULARES)
# ==============================================================================

# Dimensões das janelas laterais (quadradas)
WINDOW_SIZE = 40
WINDOW_Y_TOP = HOUSE_TOP + 50

# Janela esquerda
LEFT_WINDOW_LEFT = HOUSE_LEFT + 70
LEFT_WINDOW_RIGHT = LEFT_WINDOW_LEFT + WINDOW_SIZE
LEFT_WINDOW_BOTTOM = WINDOW_Y_TOP + WINDOW_SIZE

draw.rectangle(
    [LEFT_WINDOW_LEFT, WINDOW_Y_TOP, LEFT_WINDOW_RIGHT, LEFT_WINDOW_BOTTOM],
    fill='#B8D8E8',
    outline='#3D3D36',
    width=2
)

# Divisão vertical da janela esquerda
mid_x_left = LEFT_WINDOW_LEFT + (WINDOW_SIZE / 2)
draw.line(
    [mid_x_left, WINDOW_Y_TOP, mid_x_left, LEFT_WINDOW_BOTTOM],
    fill='#3D3D36',
    width=2
)

# Janela direita
RIGHT_WINDOW_RIGHT = HOUSE_RIGHT - 70
RIGHT_WINDOW_LEFT = RIGHT_WINDOW_RIGHT - WINDOW_SIZE
RIGHT_WINDOW_BOTTOM = WINDOW_Y_TOP + WINDOW_SIZE

draw.rectangle(
    [RIGHT_WINDOW_LEFT, WINDOW_Y_TOP, RIGHT_WINDOW_RIGHT, RIGHT_WINDOW_BOTTOM],
    fill='#B8D8E8',
    outline='#3D3D36',
    width=2
)

# Divisão vertical da janela direita
mid_x_right = RIGHT_WINDOW_LEFT + (WINDOW_SIZE / 2)
draw.line(
    [mid_x_right, WINDOW_Y_TOP, mid_x_right, RIGHT_WINDOW_BOTTOM],
    fill='#3D3D36',
    width=2
)

# ==============================================================================
# RENDERIZAÇÃO DA PORTA
# ==============================================================================

# Dimensões da porta (mais alta que larga)
DOOR_WIDTH = 55
DOOR_HEIGHT = 85

# Centralização horizontal da porta
DOOR_LEFT = ROOF_PEAK_X - (DOOR_WIDTH / 2)
DOOR_RIGHT = DOOR_LEFT + DOOR_WIDTH
DOOR_TOP = HOUSE_BOTTOM - DOOR_HEIGHT
DOOR_BOTTOM_POS = HOUSE_BOTTOM

# Desenhar porta (vermelho)
draw.rectangle(
    [DOOR_LEFT, DOOR_TOP, DOOR_RIGHT, DOOR_BOTTOM_POS],
    fill='#C74D47',
    outline='#3D3D36',
    width=2
)

# Painéis decorativos na porta (dois retângulos)
panel_margin = 8

# Painel superior
draw.rectangle(
    [
        DOOR_LEFT + panel_margin,
        DOOR_TOP + 8,
        DOOR_RIGHT - panel_margin,
        DOOR_TOP + 28
    ],
    fill=None,
    outline='#8B3A35',
    width=2
)

# Painel inferior
draw.rectangle(
    [
        DOOR_LEFT + panel_margin,
        DOOR_TOP + 35,
        DOOR_RIGHT - panel_margin,
        DOOR_BOTTOM_POS - 8
    ],
    fill=None,
    outline='#8B3A35',
    width=2
)

# Maçaneta da porta (círculo pequeno)
knob_x = DOOR_RIGHT - 15
knob_y = DOOR_BOTTOM_POS - 40
knob_radius = 3

draw.ellipse(
    [knob_x - knob_radius, knob_y - knob_radius,
     knob_x + knob_radius, knob_y + knob_radius],
    fill='#FFD700'
)

# ==============================================================================
# RENDERIZAÇÃO DA JANELA INFERIOR COM GRADE (4 QUADRADOS)
# ==============================================================================

# Janela com grade 2x2 - lado direito inferior
GRID_WINDOW_SIZE = 45
GRID_WINDOW_LEFT = HOUSE_RIGHT - 140
GRID_WINDOW_RIGHT = GRID_WINDOW_LEFT + GRID_WINDOW_SIZE
GRID_WINDOW_TOP = HOUSE_TOP + 120
GRID_WINDOW_BOTTOM = GRID_WINDOW_TOP + GRID_WINDOW_SIZE

# Desenhar janela
draw.rectangle(
    [GRID_WINDOW_LEFT, GRID_WINDOW_TOP, GRID_WINDOW_RIGHT, GRID_WINDOW_BOTTOM],
    fill='#B8D8E8',
    outline='#3D3D36',
    width=2
)

# Grade 2x2 (4 quadrados)
mid_x = (GRID_WINDOW_LEFT + GRID_WINDOW_RIGHT) / 2
mid_y = (GRID_WINDOW_TOP + GRID_WINDOW_BOTTOM) / 2

# Linha vertical central
draw.line(
    [mid_x, GRID_WINDOW_TOP, mid_x, GRID_WINDOW_BOTTOM],
    fill='#3D3D36',
    width=2
)

# Linha horizontal central
draw.line(
    [GRID_WINDOW_LEFT, mid_y, GRID_WINDOW_RIGHT, mid_y],
    fill='#3D3D36',
    width=2
)

# ==============================================================================
# RENDERIZAÇÃO DOS DEGRAUS DA ENTRADA
# ==============================================================================

# Degrau superior (próximo à porta)
step1_width = DOOR_WIDTH + 20
step1_height = 10
step1_left = ROOF_PEAK_X - (step1_width / 2)
step1_right = ROOF_PEAK_X + (step1_width / 2)

draw.rectangle(
    [step1_left, HOUSE_BOTTOM, step1_right, HOUSE_BOTTOM + step1_height],
    fill='#9B9B8D',
    outline='#3D3D36',
    width=2
)

# Degrau inferior (mais largo)
step2_width = step1_width + 20
step2_left = ROOF_PEAK_X - (step2_width / 2)
step2_right = ROOF_PEAK_X + (step2_width / 2)

draw.rectangle(
    [step2_left, HOUSE_BOTTOM + step1_height, 
     step2_right, HOUSE_BOTTOM + (step1_height * 2)],
    fill='#8B8B7D',
    outline='#3D3D36',
    width=2
)

# ==============================================================================
# LINHA DE BASE DA FUNDAÇÃO
# ==============================================================================

# Linha horizontal que define a base da casa
draw.line(
    [HOUSE_LEFT - 20, HOUSE_BOTTOM, HOUSE_RIGHT + 20, HOUSE_BOTTOM],
    fill='#3D3D36',
    width=3
)

# ==============================================================================
# SALVAR E EXIBIR RESULTADO
# ==============================================================================

import os

# Criar pasta 'img' se não existir
output_dir = 'img'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
    print(f"Pasta '{output_dir}' criada com sucesso!")

# Caminho completo do arquivo
output_path = os.path.join(output_dir, 'casa_renderizada.png')

# Salvar imagem no disco
img.save(output_path)
print("=" * 80)
print("RENDERIZAÇÃO CONCLUÍDA COM SUCESSO!")
print("=" * 80)
print(f"Resolução da imagem: {WIDTH}x{HEIGHT} pixels")
print(f"Dimensões da casa: {HOUSE_WIDTH:.0f}x{HOUSE_BODY_HEIGHT:.0f} pixels")
print(f"Altura total (com telhado): {(HOUSE_BODY_HEIGHT + ROOF_HEIGHT):.0f} pixels")
print(f"Arquivo salvo em: {output_path}")
print("=" * 80)
print("\nElementos renderizados:")
print("✓ Telhado triangular")
print("✓ Corpo da casa com textura de madeira")
print("✓ Janela circular no sótão")
print("✓ Duas janelas laterais")
print("✓ Porta centralizada com painéis decorativos")
print("✓ Janela com grade 2x2")
print("✓ Degraus na entrada")
print("=" * 80)

# Exibir imagem (se ambiente suportar)
img.show()