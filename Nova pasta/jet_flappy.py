import pygame
import random
import sys

# Inicializa o Pygame e o mixer de som
pygame.init()
pygame.mixer.init()

# Configurações da tela
LARGURA = 400
ALTURA = 550  # um pouco menor para ter menos céu
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Flappy Jetpack")

# Cores
BRANCO = (255, 255, 255)

# Carregar imagens
fundo = pygame.image.load("ceu.png")
nuvem = pygame.image.load("nuvem legal.png")
grama = pygame.image.load("grama.png")
fumaça = pygame.image.load("fumaça.png")
cano_img = pygame.image.load("CanoDoMario0.png")
jogador_img = pygame.image.load("bird.png")

# Som de chamas 🔥
som_chama = pygame.mixer.Sound("blazing-fire-394355.mp3")

# Variáveis do jogo
x_jogador = 50
y_jogador = 300
velocidade_y = 0
gravidade = 0.5
pulos = []
cano_largura = 70
cano_espaco = 180
velocidade_jogo = 3
pontos = 0

# Função para gerar canos
def gerar_cano():
    altura = random.randint(150, 400)
    return {"x": LARGURA, "y": altura}

canos = [gerar_cano()]

# Função para desenhar tudo
def desenhar_jogo():
    tela.blit(fundo, (0, 0))
    tela.blit(nuvem, (50, 50))

    # Grama atrás dos canos
    tela.blit(grama, (0, ALTURA - 100))

    # Desenhar canos
    for cano in canos:
        tela.blit(cano_img, (cano["x"], cano["y"]))
        cano_invertido = pygame.transform.flip(cano_img, False, True)
        tela.blit(cano_invertido, (cano["x"], cano["y"] - cano_espaco - cano_img.get_height()))

    # Jogador e fumaça
    tela.blit(jogador_img, (x_jogador, y_jogador))
    for fx, fy in pulos:
        tela.blit(fumaça, (fx, fy))

    pygame.display.update()

# Loop principal
clock = pygame.time.Clock()
rodando = True
while rodando:
    clock.tick(60)
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False
        if evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_SPACE:
                velocidade_y = -7
                som_chama.play()  # 🔥 toca o som a cada pulo
                pulos.append((x_jogador - 10, y_jogador + 10))

    velocidade_y += gravidade
    y_jogador += velocidade_y

    # Atualizar canos
    for cano in canos:
        cano["x"] -= velocidade_jogo

    if canos[-1]["x"] < 250:
        canos.append(gerar_cano())

    if canos[0]["x"] < -cano_largura:
        canos.pop(0)
        pontos += 1
        if pontos % 10 == 0:
            velocidade_jogo += 0.5

    # Atualizar fumaça
    novas_fumacas = []
    for fx, fy in pulos:
        fx -= 3
        fy -= 1
        if fx > -20:
            novas_fumacas.append((fx, fy))
    pulos = novas_fumacas

    # Colisão: só morre se tocar na parte de baixo da grama
    if y_jogador + jogador_img.get_height() >= ALTURA - 30:
        y_jogador = ALTURA - 30 - jogador_img.get_height()
        velocidade_y = 0

    desenhar_jogo()

pygame.quit()
sys.exit()