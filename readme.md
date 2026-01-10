# 🏠 Renderização de uma Casa - Computação Gráfica

Projeto acadêmico de renderização 2D desenvolvido para a disciplina de Computação Gráfica do ISPTEC.

## 📋 Informações do Projeto

- **Aluno:** Henrique Xavier Pinto Delacth Mendes
- **Número:** 20221014
- **Instituição:** ISPTEC
- **Professor:** Admiro Dionísio
- **Data:** 10 de Dezembro de 2025
- **Disciplina:** Computação Gráfica

## 📖 Sobre o Projeto

Este projeto implementa um algoritmo em Python que renderiza uma representação gráfica completa de uma casa utilizando a biblioteca Pillow. O exercício aplica conceitos fundamentais de computação gráfica como resolução de imagem, sistemas de coordenadas 2D e primitivas geométricas.

## 🎯 Elementos Renderizados

A casa inclui os seguintes componentes:

- ✅ Telhado triangular
- ✅ Corpo da casa com textura de madeira
- ✅ Janela circular no sótão com cruz divisória
- ✅ Duas janelas laterais simétricas
- ✅ Porta centralizada com painéis decorativos
- ✅ Janela inferior com grade 2x2
- ✅ Degraus de entrada (dois níveis)
- ✅ Chão/base da casa

## 🛠️ Tecnologias

- **Python 3.8+**
- **Pillow (PIL)** - Biblioteca de manipulação de imagens

## 📁 Estrutura do Projeto

```
projeto-casa/
│
├── NhaCasa.py          # Código principal
├── README.md           # Documentação
├── teste.html          # Animação em 3D   
│
└── img/                         # Pasta de saída
|   └── casa_renderizada.png     # Imagem gerada
| 
└── js/ 
|   └── script.js
| 
└── css/ 
    └── style.css
```

## 🚀 Como Executar

### 1. Instalar dependências

```bash
pip install Pillow
```

### 2. Executar o programa

```bash
python casa_renderizada.py
```

### 3. Resultado

A pasta `img/` será criada automaticamente e a imagem será salva como `casa_renderizada.png`.

**Saída no terminal:**
```
================================================================================
RENDERIZAÇÃO CONCLUÍDA COM SUCESSO!
================================================================================
Resolução da imagem: 800x600 pixels
Dimensões da casa: 400x210 pixels
Arquivo salvo em: img/casa_renderizada.png
================================================================================
```

## 📊 Especificações Técnicas

### Resolução
- **Dimensões:** 800x600 pixels
- **Proporção:** 4:3
- **Formato:** PNG

### Geometria
- Casa ocupa 50% da largura da tela (400px)
- Casa ocupa 35% da altura da tela (210px)
- Telhado com 136 pixels de altura
- Todos elementos proporcionalmente dimensionados

### Cores Principais
| Elemento | Cor                        |
|----------|----------------------------|
| Fundo    | Bege claro (#F5EFD8)       |
| Paredes  | Verde acinzentado (#A8B5A0)|
| Telhado  | Cinza escuro (#6B6B5D)     |
| Porta    | Vermelho tijolo (#C74D47)  |
| Janelas  | Azul claro (#B8D8E8)       |

## 📐 Conceitos de Computação Gráfica

Este projeto aplica os seguintes conceitos:

1. **Resolução de Imagem** - Escolha justificada de 800x600 pixels
2. **Sistema de Coordenadas 2D** - Origem no canto superior esquerdo
3. **Primitivas Geométricas** - Retângulos, triângulos, círculos e linhas
4. **Cálculos Proporcionais** - Dimensionamento baseado em percentuais
5. **Renderização** - Ordem de desenho e preenchimento de formas

## 📝 Documentação

O código contém comentários detalhados explicando:
- Cada cálculo geométrico realizado
- Justificativas das escolhas de dimensões
- Explicação do sistema de coordenadas
- Proporções e posicionamento dos elementos

## 🎓 Requisitos Atendidos

- ✅ Estrutura principal (paredes)
- ✅ Telhado
- ✅ Porta
- ✅ Janelas
- ✅ Resolução justificada
- ✅ Projeção explicada
- ✅ Geometria calculada e documentada
- ✅ Cores aplicadas (extra)

## 👤 Autor

**Henrique Xavier Pinto Delacth Mendes**  
Número: 20221014  
ISPTEC - Computação Gráfica  
Professor: Admiro Dionísio

---

*Desenvolvido para a disciplina de Computação Gráfica - ISPTEC 2025*
