"""
Projeto: Casa 2D com Sistema de Coordenadas Cartesianas
Descrição: Desenho técnico de uma casa 2D baseado em sketch arquitetônico
           com eixos cartesianos, coordenadas nomeadas e elementos detalhados.
Autor: Sistema de Desenho Técnico
Data: Dezembro 2024
"""

from PIL import Image, ImageDraw, ImageFont
import math

class Coordenada:
    """Classe para representar coordenadas 2D"""
    def __init__(self, x, y, nome):
        self.x = x
        self.y = y
        self.nome = nome
    
    def __repr__(self):
        return f"{self.nome}: ({self.x}, {self.y})"
    
    def tupla(self):
        return (self.x, self.y)

class GerenciadorCoordenadas:
    """Gerencia todas as coordenadas do projeto"""
    def __init__(self):
        self.coordenadas = []
        self.contador = 0
    
    def adicionar(self, x, y, descricao=""):
        self.contador += 1
        nome = f"P{self.contador}"
        coord = Coordenada(x, y, nome)
        self.coordenadas.append((coord, descricao))
        return coord
    
    def listar_por_categoria(self, categoria):
        print(f"\n{'='*75}")
        print(f"  {categoria}")
        print(f"{'='*75}")
        for coord, desc in self.coordenadas:
            if categoria.lower() in desc.lower():
                print(f"  {coord.nome:6} = ({coord.x:5}, {coord.y:5})  ->  {desc}")

class CasaTecnica2D:
    """Classe para desenho técnico da casa com eixos cartesianos"""
    
    def __init__(self, largura=1400, altura=900):
        self.largura = largura
        self.altura = altura
        self.imagem = Image.new('RGB', (largura, altura), color='#F8F9FA')
        self.draw = ImageDraw.Draw(self.imagem, 'RGBA')
        self.coords = GerenciadorCoordenadas()
        
        # Origem do sistema de coordenadas (centro-inferior)
        self.origem_x = largura // 2
        self.origem_y = altura - 150
        
        # Carregar fonte
        try:
            self.font_small = ImageFont.truetype("arial.ttf", 11)
            self.font_medium = ImageFont.truetype("arial.ttf", 14)
            self.font_large = ImageFont.truetype("arial.ttf", 16)
        except:
            self.font_small = ImageFont.load_default()
            self.font_medium = ImageFont.load_default()
            self.font_large = ImageFont.load_default()
    
    def converter_coords(self, x, y):
        """Converte coordenadas cartesianas para coordenadas de pixel"""
        pixel_x = self.origem_x + x
        pixel_y = self.origem_y - y
        return (pixel_x, pixel_y)
    
    def desenhar_eixos_cartesianos(self):
        """Desenha o sistema de eixos cartesianos com grid"""
        print("\n" + "="*75)
        print("  SISTEMA DE COORDENADAS CARTESIANAS")
        print("="*75)
        print(f"  Origem: ({self.origem_x}, {self.origem_y}) pixels")
        print(f"  Conversão: Cartesiano (x, y) → Pixel (x+origem_x, origem_y-y)")
        
        # Grid de fundo
        for x in range(-600, 700, 50):
            px1, py1 = self.converter_coords(x, -100)
            px2, py2 = self.converter_coords(x, 500)
            cor = '#D0D0D0' if x % 100 != 0 else '#B0B0B0'
            self.draw.line([(px1, py1), (px2, py2)], fill=cor, width=1)
        
        for y in range(-100, 550, 50):
            px1, py1 = self.converter_coords(-600, y)
            px2, py2 = self.converter_coords(600, y)
            cor = '#D0D0D0' if y % 100 != 0 else '#B0B0B0'
            self.draw.line([(px1, py1), (px2, py2)], fill=cor, width=1)
        
        # Eixo X (horizontal)
        px1, py = self.converter_coords(-600, 0)
        px2, _ = self.converter_coords(600, 0)
        self.draw.line([(px1, py), (px2, py)], fill='#2C3E50', width=3)
        
        # Seta X
        self.draw.polygon([
            (px2, py),
            (px2 - 15, py - 8),
            (px2 - 15, py + 8)
        ], fill='#2C3E50')
        
        # Eixo Y (vertical)
        px, py1 = self.converter_coords(0, -100)
        _, py2 = self.converter_coords(0, 500)
        self.draw.line([(px, py1), (px, py2)], fill='#2C3E50', width=3)
        
        # Seta Y
        self.draw.polygon([
            (px, py2),
            (px - 8, py2 + 15),
            (px + 8, py2 + 15)
        ], fill='#2C3E50')
        
        # Labels dos eixos
        self.draw.text((px2 - 25, py + 15), "X", fill='#2C3E50', font=self.font_large)
        self.draw.text((px + 15, py2 + 5), "Y", fill='#2C3E50', font=self.font_large)
        
        # Marcações numéricas
        for x in range(-600, 650, 100):
            if x == 0:
                continue
            px, py = self.converter_coords(x, 0)
            self.draw.line([(px, py - 8), (px, py + 8)], fill='#2C3E50', width=2)
            self.draw.text((px - 15, py + 12), str(x), fill='#34495E', font=self.font_small)
        
        for y in range(0, 550, 100):
            if y == 0:
                continue
            px, py = self.converter_coords(0, y)
            self.draw.line([(px - 8, py), (px + 8, py)], fill='#2C3E50', width=2)
            self.draw.text((px + 12, py - 8), str(y), fill='#34495E', font=self.font_small)
        
        # Origem (0,0)
        px, py = self.converter_coords(0, 0)
        self.draw.text((px + 10, py + 10), "O(0,0)", fill='#E74C3C', font=self.font_medium)
    
    def desenhar_sombra_casa(self):
        """Desenha a sombra projetada da casa"""
        offset_x, offset_y = 15, -10
        
        # Sombra do corpo
        sombra_corpo = [
            self.converter_coords(-100 + offset_x, 0 + offset_y),
            self.converter_coords(-100 + offset_x, 250 + offset_y),
            self.converter_coords(100 + offset_x, 250 + offset_y),
            self.converter_coords(100 + offset_x, 0 + offset_y)
        ]
        self.draw.polygon(sombra_corpo, fill=(0, 0, 0, 40))
        
        # Sombra do teto
        sombra_teto = [
            self.converter_coords(-120 + offset_x, 250 + offset_y),
            self.converter_coords(0 + offset_x, 350 + offset_y),
            self.converter_coords(120 + offset_x, 250 + offset_y)
        ]
        self.draw.polygon(sombra_teto, fill=(0, 0, 0, 40))
    
    def desenhar_corpo_casa(self):
        """Desenha o corpo principal da casa (paredes)"""
        # Coordenadas do corpo retangular
        P1 = self.coords.adicionar(-100, 0, "CORPO - Canto inferior esquerdo")
        P2 = self.coords.adicionar(-100, 250, "CORPO - Canto superior esquerdo")
        P3 = self.coords.adicionar(100, 250, "CORPO - Canto superior direito")
        P4 = self.coords.adicionar(100, 0, "CORPO - Canto inferior direito")
        
        corpo = [
            self.converter_coords(P1.x, P1.y),
            self.converter_coords(P2.x, P2.y),
            self.converter_coords(P3.x, P3.y),
            self.converter_coords(P4.x, P4.y)
        ]
        
        # Desenhar corpo com preenchimento
        self.draw.polygon(corpo, fill='#E8DCC0', outline='#8B7355', width=3)
        
        # Adicionar linhas de profundidade (lado esquerdo mais escuro)
        linha_esquerda = [
            self.converter_coords(-100, 0),
            self.converter_coords(-100, 250),
            self.converter_coords(-85, 250),
            self.converter_coords(-85, 0)
        ]
        self.draw.polygon(linha_esquerda, fill=(0, 0, 0, 25))
        
        # Marcar vértices
        for p, nome in [(P1, "P1"), (P2, "P2"), (P3, "P3"), (P4, "P4")]:
            px, py = self.converter_coords(p.x, p.y)
            self.draw.ellipse([(px-4, py-4), (px+4, py+4)], fill='#E74C3C', outline='#C0392B')
            self.draw.text((px+8, py-12), nome, fill='#E74C3C', font=self.font_medium)
    
    def desenhar_teto(self):
        """Desenha o telhado triangular"""
        P5 = self.coords.adicionar(-120, 250, "TETO - Base esquerda")
        P6 = self.coords.adicionar(0, 350, "TETO - Pico central")
        P7 = self.coords.adicionar(120, 250, "TETO - Base direita")
        
        teto = [
            self.converter_coords(P5.x, P5.y),
            self.converter_coords(P6.x, P6.y),
            self.converter_coords(P7.x, P7.y)
        ]
        
        # Desenhar teto com preenchimento
        self.draw.polygon(teto, fill='#A0522D', outline='#654321', width=3)
        
        # Lado esquerdo mais escuro (sombra)
        lado_esq = [
            self.converter_coords(-120, 250),
            self.converter_coords(0, 350),
            self.converter_coords(0, 250)
        ]
        self.draw.polygon(lado_esq, fill=(0, 0, 0, 35))
        
        # Linhas de telhas
        for i in range(260, 350, 15):
            x_start = -120 + (i - 250) * 1.2
            px1, py1 = self.converter_coords(x_start, i)
            px2, py2 = self.converter_coords(0, i)
            self.draw.line([(px1, py1), (px2, py2)], fill='#654321', width=2)
            
            px3, py3 = self.converter_coords(0, i)
            x_end = 120 - (i - 250) * 1.2
            px4, py4 = self.converter_coords(x_end, i)
            self.draw.line([(px3, py3), (px4, py4)], fill='#8B4513', width=2)
        
        # Marcar vértices
        for p, nome in [(P5, "P5"), (P6, "P6"), (P7, "P7")]:
            px, py = self.converter_coords(p.x, p.y)
            self.draw.ellipse([(px-4, py-4), (px+4, py+4)], fill='#E74C3C', outline='#C0392B')
            self.draw.text((px+8, py-12), nome, fill='#E74C3C', font=self.font_medium)
    
    def desenhar_porta(self):
        """Desenha a porta central"""
        P8 = self.coords.adicionar(-25, 0, "PORTA - Canto inferior esquerdo")
        P9 = self.coords.adicionar(-25, 80, "PORTA - Canto superior esquerdo")
        P10 = self.coords.adicionar(25, 80, "PORTA - Canto superior direito")
        P11 = self.coords.adicionar(25, 0, "PORTA - Canto inferior direito")
        
        porta = [
            self.converter_coords(P8.x, P8.y),
            self.converter_coords(P9.x, P9.y),
            self.converter_coords(P10.x, P10.y),
            self.converter_coords(P11.x, P11.y)
        ]
        
        # Desenhar porta
        self.draw.polygon(porta, fill='#654321', outline='#3E2723', width=2)
        
        # Linhas verticais de madeira
        for x in range(-20, 26, 10):
            px1, py1 = self.converter_coords(x, 0)
            px2, py2 = self.converter_coords(x, 80)
            self.draw.line([(px1, py1), (px2, py2)], fill=(80, 50, 30, 50), width=1)
        
        # Maçaneta
        P12 = self.coords.adicionar(18, 40, "PORTA - Maçaneta")
        px, py = self.converter_coords(P12.x, P12.y)
        self.draw.ellipse([(px-3, py-3), (px+3, py+3)], fill='#FFD700', outline='#DAA520')
        
        # Marcar vértices
        for p, nome in [(P8, "P8"), (P9, "P9"), (P10, "P10"), (P11, "P11"), (P12, "P12")]:
            px, py = self.converter_coords(p.x, p.y)
            self.draw.ellipse([(px-3, py-3), (px+3, py+3)], fill='#3498DB', outline='#2980B9')
            offset_x = -35 if p.x < 0 else 8
            offset_y = -12 if nome in ["P9", "P10"] else 8
            self.draw.text((px+offset_x, py+offset_y), nome, fill='#3498DB', font=self.font_small)
    
    def desenhar_janela(self, x_centro, y_centro, largura, altura, descricao):
        """Desenha uma janela com coordenadas nomeadas"""
        P_sup_esq = self.coords.adicionar(x_centro - largura//2, y_centro + altura//2, 
                                          f"JANELA {descricao} - Superior esquerdo")
        P_inf_esq = self.coords.adicionar(x_centro - largura//2, y_centro - altura//2, 
                                          f"JANELA {descricao} - Inferior esquerdo")
        P_inf_dir = self.coords.adicionar(x_centro + largura//2, y_centro - altura//2, 
                                          f"JANELA {descricao} - Inferior direito")
        P_sup_dir = self.coords.adicionar(x_centro + largura//2, y_centro + altura//2, 
                                          f"JANELA {descricao} - Superior direito")
        
        janela = [
            self.converter_coords(P_sup_esq.x, P_sup_esq.y),
            self.converter_coords(P_inf_esq.x, P_inf_esq.y),
            self.converter_coords(P_inf_dir.x, P_inf_dir.y),
            self.converter_coords(P_sup_dir.x, P_sup_dir.y)
        ]
        
        # Desenhar janela
        self.draw.polygon(janela, fill='#87CEEB', outline='#4682B4', width=2)
        
        # Cruz divisória
        px_c, py_c = self.converter_coords(x_centro, y_centro)
        px_esq, _ = self.converter_coords(x_centro - largura//2, y_centro)
        px_dir, _ = self.converter_coords(x_centro + largura//2, y_centro)
        _, py_sup = self.converter_coords(x_centro, y_centro + altura//2)
        _, py_inf = self.converter_coords(x_centro, y_centro - altura//2)
        
        self.draw.line([(px_c, py_sup), (px_c, py_inf)], fill='#4682B4', width=2)
        self.draw.line([(px_esq, py_c), (px_dir, py_c)], fill='#4682B4', width=2)
        
        # Reflexo
        reflexo = [
            self.converter_coords(x_centro - largura//2, y_centro + altura//2),
            self.converter_coords(x_centro - largura//2, y_centro),
            self.converter_coords(x_centro + largura//2, y_centro + altura//2)
        ]
        self.draw.polygon(reflexo, fill=(255, 255, 255, 60))
        
        # Marcar vértices
        pontos = [
            (P_sup_esq, f"P{P_sup_esq.nome[1:]}"),
            (P_inf_esq, f"P{P_inf_esq.nome[1:]}"),
            (P_inf_dir, f"P{P_inf_dir.nome[1:]}"),
            (P_sup_dir, f"P{P_sup_dir.nome[1:]}")
        ]
        
        for p, nome in pontos:
            px, py = self.converter_coords(p.x, p.y)
            self.draw.ellipse([(px-3, py-3), (px+3, py+3)], fill='#9B59B6', outline='#8E44AD')
            offset_x = -30 if p.x < x_centro else 8
            offset_y = -12 if p.y > y_centro else 8
            self.draw.text((px+offset_x, py+offset_y), nome, fill='#9B59B6', font=self.font_small)
    
    def desenhar_janelas(self):
        """Desenha todas as janelas"""
        # Janela no eixo X NEGATIVO (esquerda)
        self.desenhar_janela(-60, 170, 30, 40, "ESQUERDA (X<0)")
        
        # Janelas no eixo X POSITIVO (direita) - 2 janelas pequenas empilhadas
        self.desenhar_janela(60, 170, 30, 40, "DIREITA 1 (X>0)")
        self.desenhar_janela(60, 90, 30, 40, "DIREITA 2 (X>0)")
    
    def desenhar_arvore(self):
        """Desenha uma árvore no eixo X negativo"""
        # Tronco
        P_tronco_1 = self.coords.adicionar(-250, 0, "ÁRVORE - Tronco inferior esquerdo")
        P_tronco_2 = self.coords.adicionar(-250, 60, "ÁRVORE - Tronco superior esquerdo")
        P_tronco_3 = self.coords.adicionar(-230, 60, "ÁRVORE - Tronco superior direito")
        P_tronco_4 = self.coords.adicionar(-230, 0, "ÁRVORE - Tronco inferior direito")
        
        tronco = [
            self.converter_coords(P_tronco_1.x, P_tronco_1.y),
            self.converter_coords(P_tronco_2.x, P_tronco_2.y),
            self.converter_coords(P_tronco_3.x, P_tronco_3.y),
            self.converter_coords(P_tronco_4.x, P_tronco_4.y)
        ]
        
        # Desenhar tronco
        self.draw.polygon(tronco, fill='#8B4513', outline='#654321', width=2)
        
        # Copa (círculos)
        P_copa_1 = self.coords.adicionar(-240, 90, "ÁRVORE - Copa centro")
        P_copa_2 = self.coords.adicionar(-260, 75, "ÁRVORE - Copa esquerda")
        P_copa_3 = self.coords.adicionar(-220, 75, "ÁRVORE - Copa direita")
        
        copas = [
            (P_copa_1, 35, '#228B22'),
            (P_copa_2, 28, '#2E8B57'),
            (P_copa_3, 28, '#2E8B57')
        ]
        
        for coord, raio, cor in copas:
            px, py = self.converter_coords(coord.x, coord.y)
            self.draw.ellipse([(px-raio, py-raio), (px+raio, py+raio)], 
                            fill=cor, outline='#006400', width=2)
        
        # Marcar vértices do tronco
        vertices_tronco = [P_tronco_1, P_tronco_2, P_tronco_3, P_tronco_4]
        for p in vertices_tronco:
            px, py = self.converter_coords(p.x, p.y)
            nome = f"P{p.nome[1:]}"
            self.draw.ellipse([(px-3, py-3), (px+3, py+3)], fill='#27AE60', outline='#229954')
            self.draw.text((px-30, py-5), nome, fill='#27AE60', font=self.font_small)
        
        # Marcar centros da copa
        for coord in [P_copa_1, P_copa_2, P_copa_3]:
            px, py = self.converter_coords(coord.x, coord.y)
            nome = f"P{coord.nome[1:]}"
            self.draw.ellipse([(px-3, py-3), (px+3, py+3)], fill='#27AE60', outline='#229954')
            self.draw.text((px+8, py-8), nome, fill='#27AE60', font=self.font_small)
    
    def gerar_relatorio_coordenadas(self):
        """Gera relatório detalhado de coordenadas"""
        self.coords.listar_por_categoria("CORPO")
        self.coords.listar_por_categoria("TETO")
        self.coords.listar_por_categoria("PORTA")
        self.coords.listar_por_categoria("JANELA")
        self.coords.listar_por_categoria("ÁRVORE")
        
        print(f"\n{'='*75}")
        print(f"  TOTAL DE PONTOS CATALOGADOS: {self.coords.contador}")
        print(f"  TOTAL DE POLÍGONOS: 7 (corpo, teto, porta, 3 janelas, árvore)")
        print(f"{'='*75}\n")
    
    def executar(self):
        """Executa o desenho completo"""
        print("\n" + "█"*75)
        print("█" + " "*73 + "█")
        print("█" + "  CASA 2D - DESENHO TÉCNICO COM COORDENADAS CARTESIANAS".center(73) + "█")
        print("█" + "  Projeto Acadêmico - Computação Gráfica com Pillow".center(73) + "█")
        print("█" + " "*73 + "█")
        print("█"*75)
        
        # Desenhar sistema de coordenadas
        self.desenhar_eixos_cartesianos()
        
        # Desenhar elementos da casa
        print("\n  [1/6] Desenhando sombra da casa...")
        self.desenhar_sombra_casa()
        
        print("  [2/6] Desenhando corpo da casa...")
        self.desenhar_corpo_casa()
        
        print("  [3/6] Desenhando telhado...")
        self.desenhar_teto()
        
        print("  [4/6] Desenhando porta...")
        self.desenhar_porta()
        
        print("  [5/6] Desenhando janelas...")
        self.desenhar_janelas()
        
        print("  [6/6] Desenhando árvore...")
        self.desenhar_arvore()
        
        # Gerar relatório
        print("\n  Gerando relatório de coordenadas...")
        self.gerar_relatorio_coordenadas()
        
        # Salvar
        self.imagem.save('casa_2d_tecnica.png', quality=95, dpi=(300, 300))
        
        print("="*75)
        print("  ✓ Desenho técnico concluído!")
        print("  ✓ Arquivo: casa_2d_tecnica.png")
        print("  ✓ Resolução: 1400x900 pixels @ 300 DPI")
        print("  ✓ Sistema: Coordenadas Cartesianas com origem em (0,0)")
        print("="*75 + "\n")
        
        try:
            self.imagem.show()
        except:
            print("  [INFO] Abra o arquivo casa_2d_tecnica.png para visualizar\n")

# ==================== EXECUÇÃO ====================
if __name__ == "__main__":
    casa = CasaTecnica2D(largura=1400, altura=900)
    casa.executar()