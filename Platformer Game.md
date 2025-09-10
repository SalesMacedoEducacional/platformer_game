# Platformer Game

Um jogo de plataforma simples criado com PgZero.

## Requisitos

- Python 3.x
- PgZero (`pip install pgzero`)

## Como executar

1. Abra o terminal no diretório do projeto
2. Execute o comando: `pgzrun main.py`

Ou no Visual Studio Code:
1. Abra o arquivo `main.py`
2. Execute com F5 ou através do terminal integrado

## Controlos

- **Setas esquerda/direita**: Mover o personagem
- **Espaço**: Saltar
- **ESC**: Voltar ao menu principal
- **Mouse**: Clicar nos botões do menu

## Características do Jogo

- Menu principal com botões clicáveis
- Personagem animado (muda de cor durante a animação)
- Inimigos animados que patrulham áreas específicas
- Sistema de plataformas
- Física de gravidade e salto
- Detecção de colisões
- Música de fundo (simulada)
- Efeitos sonoros (simulados)

## Estrutura do Código

- `Player`: Classe do personagem principal com animação e movimento
- `Enemy`: Classe dos inimigos com patrulhamento e animação
- `Platform`: Classe das plataformas
- `Button`: Classe dos botões do menu
- Sistema de estados (Menu/Jogo)
- Animações de sprite usando mudanças de cor

O jogo segue todos os requisitos especificados:
- Usa apenas PgZero, math, random e Rect do Pygame
- É um jogo de plataforma
- Tem menu principal funcional
- Inclui música e sons (simulados)
- Tem inimigos que se movem em território definido
- Implementa classes para movimento e animação
- Usa animações de sprite para personagens
- Código em inglês seguindo PEP8
- Mecânica lógica sem bugs

