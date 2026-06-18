from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import random
import math
import sys

# ==========================================================
# TRABALHO FINAL - COMPUTAÇÃO GRÁFICA
# Projeto: Snake 3D Melhorado com OpenGL
# ==========================================================

largura_janela = 1100
altura_janela = 760

colunas = 22
linhas = 22
tamanho_bloco = 1.0

snake = [(11, 11), (10, 11), (9, 11)]
direcao = (1, 0)
proxima_direcao = (1, 0)

comida = (15, 11)
obstaculos = []

pontuacao = 0
game_over = False
pausado = False
velocidade_ms = 150

angulo_comida = 0.0
pulsacao_comida = 0.0

angulo_camera = 42.0
distancia_camera = 34.0
altura_camera = 23.0

mostrar_grade = True
mostrar_sombras = True

id_textura_chao = None


def criar_textura_xadrez():
    tamanho = 96
    dados = []

    for y in range(tamanho):
        for x in range(tamanho):
            bloco = 12

            if ((x // bloco) + (y // bloco)) % 2 == 0:
                r, g, b = 75, 135, 75
            else:
                r, g, b = 45, 95, 55

            variacao = random.randint(-8, 8)
            r = max(0, min(255, r + variacao))
            g = max(0, min(255, g + variacao))
            b = max(0, min(255, b + variacao))

            dados.extend([r, g, b])

    textura = glGenTextures(1)
    glBindTexture(GL_TEXTURE_2D, textura)

    glTexImage2D(
        GL_TEXTURE_2D,
        0,
        GL_RGB,
        tamanho,
        tamanho,
        0,
        GL_RGB,
        GL_UNSIGNED_BYTE,
        bytes(dados)
    )

    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MIN_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_MAG_FILTER, GL_LINEAR)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_S, GL_REPEAT)
    glTexParameteri(GL_TEXTURE_2D, GL_TEXTURE_WRAP_T, GL_REPEAT)

    return textura


def init():
    global id_textura_chao

    glClearColor(0.035, 0.045, 0.070, 1.0)

    glEnable(GL_DEPTH_TEST)
    glShadeModel(GL_SMOOTH)

    # Iluminação
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glEnable(GL_NORMALIZE)

    glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

    glLightfv(GL_LIGHT0, GL_POSITION, [9.0, 18.0, 8.0, 1.0])
    glLightfv(GL_LIGHT0, GL_AMBIENT,  [0.20, 0.20, 0.22, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE,  [0.95, 0.95, 0.82, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [1.00, 1.00, 1.00, 1.0])

    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, [0.45, 0.45, 0.45, 1.0])
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 35.0)

    glEnable(GL_BLEND)
    glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

    glEnable(GL_TEXTURE_2D)
    id_textura_chao = criar_textura_xadrez()
    glDisable(GL_TEXTURE_2D)


def reshape(w, h):
    global largura_janela, altura_janela

    if h == 0:
        h = 1

    largura_janela = w
    altura_janela = h

    glViewport(0, 0, w, h)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45.0, w / h, 1.0, 120.0)

    glMatrixMode(GL_MODELVIEW)


def aplicar_material(cor, especular=(0.35, 0.35, 0.35, 1.0), brilho=30.0):
    glColor3f(cor[0], cor[1], cor[2])
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, especular)
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, brilho)


def posicao_mundo(celula):
    x, z = celula
    mundo_x = (x - colunas / 2) * tamanho_bloco + tamanho_bloco / 2
    mundo_z = (z - linhas / 2) * tamanho_bloco + tamanho_bloco / 2
    return mundo_x, mundo_z


def desenhar_cubo(tamanho=1.0):
    glutSolidCube(tamanho)


def desenhar_sombra(x, z, escala=1.0):
    if not mostrar_sombras:
        return

    glDisable(GL_LIGHTING)
    glDisable(GL_TEXTURE_2D)

    glColor4f(0.0, 0.0, 0.0, 0.28)

    glPushMatrix()
    glTranslatef(x, -0.535, z)
    glScalef(escala, 1.0, escala)

    glBegin(GL_TRIANGLE_FAN)
    glVertex3f(0.0, 0.0, 0.0)

    for i in range(41):
        ang = 2 * math.pi * i / 40
        glVertex3f(math.cos(ang) * 0.42, 0.0, math.sin(ang) * 0.42)

    glEnd()

    glPopMatrix()
    glEnable(GL_LIGHTING)


def desenhar_chao():
    glEnable(GL_TEXTURE_2D)
    glBindTexture(GL_TEXTURE_2D, id_textura_chao)

    glColor3f(1.0, 1.0, 1.0)
    glMaterialfv(GL_FRONT_AND_BACK, GL_SPECULAR, [0.08, 0.08, 0.08, 1.0])
    glMaterialf(GL_FRONT_AND_BACK, GL_SHININESS, 8.0)

    largura = colunas * tamanho_bloco
    altura = linhas * tamanho_bloco

    glBegin(GL_QUADS)
    glNormal3f(0.0, 1.0, 0.0)

    glTexCoord2f(0.0, 0.0)
    glVertex3f(-largura / 2, -0.55, -altura / 2)

    glTexCoord2f(8.0, 0.0)
    glVertex3f(largura / 2, -0.55, -altura / 2)

    glTexCoord2f(8.0, 8.0)
    glVertex3f(largura / 2, -0.55, altura / 2)

    glTexCoord2f(0.0, 8.0)
    glVertex3f(-largura / 2, -0.55, altura / 2)

    glEnd()

    glDisable(GL_TEXTURE_2D)


def desenhar_grade_tabuleiro():
    if not mostrar_grade:
        return

    glDisable(GL_LIGHTING)
    glDisable(GL_TEXTURE_2D)

    largura = colunas * tamanho_bloco
    altura = linhas * tamanho_bloco

    glColor3f(0.18, 0.25, 0.20)
    glLineWidth(1)

    glBegin(GL_LINES)

    for c in range(colunas + 1):
        x = -largura / 2 + c * tamanho_bloco
        glVertex3f(x, -0.525, -altura / 2)
        glVertex3f(x, -0.525, altura / 2)

    for l in range(linhas + 1):
        z = -altura / 2 + l * tamanho_bloco
        glVertex3f(-largura / 2, -0.525, z)
        glVertex3f(largura / 2, -0.525, z)

    glEnd()

    glEnable(GL_LIGHTING)


def desenhar_bordas():
    aplicar_material((0.32, 0.32, 0.40), especular=(0.35, 0.35, 0.42, 1.0), brilho=18.0)

    largura = colunas * tamanho_bloco
    altura = linhas * tamanho_bloco

    bordas = [
        (0, -0.25, -altura / 2 - 0.35, largura + 0.9, 0.55, 0.45),
        (0, -0.25,  altura / 2 + 0.35, largura + 0.9, 0.55, 0.45),
        (-largura / 2 - 0.35, -0.25, 0, 0.45, 0.55, altura + 0.9),
        ( largura / 2 + 0.35, -0.25, 0, 0.45, 0.55, altura + 0.9)
    ]

    for x, y, z, sx, sy, sz in bordas:
        glPushMatrix()
        glTranslatef(x, y, z)
        glScalef(sx, sy, sz)
        desenhar_cubo(1.0)
        glPopMatrix()


def desenhar_obstaculos():
    for obst in obstaculos:
        x, z = posicao_mundo(obst)
        desenhar_sombra(x, z, 1.0)

        glPushMatrix()
        glTranslatef(x, 0.0, z)
        aplicar_material((0.55, 0.28, 0.12), especular=(0.25, 0.15, 0.10, 1.0), brilho=15.0)
        glScalef(0.85, 0.95, 0.85)
        desenhar_cubo(0.9)
        glPopMatrix()


def desenhar_luz_visual():
    glDisable(GL_LIGHTING)

    glPushMatrix()
    glTranslatef(9.0, 18.0, 8.0)
    glColor3f(1.0, 0.95, 0.25)
    glutSolidSphere(0.55, 24, 24)
    glPopMatrix()

    glEnable(GL_LIGHTING)


def desenhar_snake():
    for i, parte in enumerate(snake):
        x, z = posicao_mundo(parte)

        desenhar_sombra(x, z, 1.0)

        glPushMatrix()
        glTranslatef(x, 0.0, z)

        if i == 0:
            aplicar_material((0.10, 0.95, 0.25), especular=(0.65, 1.0, 0.65, 1.0), brilho=70.0)
            glScalef(1.07, 1.07, 1.07)
            desenhar_cubo(0.88)

            glDisable(GL_LIGHTING)
            glColor3f(0.0, 0.0, 0.0)

            glPushMatrix()
            glTranslatef(0.18, 0.22, 0.46)
            glutSolidSphere(0.055, 12, 12)
            glPopMatrix()

            glPushMatrix()
            glTranslatef(-0.18, 0.22, 0.46)
            glutSolidSphere(0.055, 12, 12)
            glPopMatrix()

            glEnable(GL_LIGHTING)

        else:
            if i % 2 == 0:
                aplicar_material((0.02, 0.62, 0.18), especular=(0.35, 0.75, 0.35, 1.0), brilho=35.0)
            else:
                aplicar_material((0.00, 0.48, 0.14), especular=(0.30, 0.65, 0.30, 1.0), brilho=30.0)

            desenhar_cubo(0.82)

        glPopMatrix()


def desenhar_comida():
    global angulo_comida, pulsacao_comida

    x, z = posicao_mundo(comida)

    desenhar_sombra(x, z, 1.05)

    escala = 1.0 + 0.08 * math.sin(pulsacao_comida)

    glPushMatrix()
    glTranslatef(x, 0.10, z)

    # Rotação e escala animada da comida
    glRotatef(angulo_comida, 0.0, 1.0, 0.0)
    glScalef(escala, escala, escala)

    aplicar_material((0.95, 0.04, 0.06), especular=(1.0, 0.55, 0.55, 1.0), brilho=80.0)
    glutSolidSphere(0.43, 36, 36)

    # Cabinho da maçã
    glPushMatrix()
    glTranslatef(0.0, 0.42, 0.0)
    glScalef(0.14, 0.35, 0.14)
    aplicar_material((0.32, 0.15, 0.05), especular=(0.20, 0.12, 0.05, 1.0), brilho=12.0)
    desenhar_cubo(1.0)
    glPopMatrix()

    # Folha
    glPushMatrix()
    glTranslatef(0.16, 0.56, 0.0)
    glRotatef(25, 0.0, 0.0, 1.0)
    glScalef(0.22, 0.08, 0.12)
    aplicar_material((0.05, 0.55, 0.12), especular=(0.25, 0.6, 0.25, 1.0), brilho=25.0)
    glutSolidSphere(1.0, 16, 16)
    glPopMatrix()

    glPopMatrix()


def desenhar_texto_2d(x, y, texto, fonte=GLUT_BITMAP_HELVETICA_18):
    glDisable(GL_LIGHTING)
    glDisable(GL_TEXTURE_2D)

    glMatrixMode(GL_PROJECTION)
    glPushMatrix()
    glLoadIdentity()
    gluOrtho2D(0, largura_janela, 0, altura_janela)

    glMatrixMode(GL_MODELVIEW)
    glPushMatrix()
    glLoadIdentity()

    glColor3f(1.0, 1.0, 1.0)
    glRasterPos2f(x, y)

    for c in texto:
        glutBitmapCharacter(fonte, ord(c))

    glPopMatrix()

    glMatrixMode(GL_PROJECTION)
    glPopMatrix()

    glMatrixMode(GL_MODELVIEW)

    glEnable(GL_LIGHTING)


def desenhar_interface():
    desenhar_texto_2d(20, altura_janela - 30, "Trabalho Final - Snake 3D com OpenGL", GLUT_BITMAP_HELVETICA_18)
    desenhar_texto_2d(20, altura_janela - 58, f"Pontuacao: {pontuacao}", GLUT_BITMAP_HELVETICA_18)

    desenhar_texto_2d(
        20,
        45,
        "Setas: mover | A/D: girar camera | W/S: zoom | P: pausar | G: grade | T: sombras | R: reiniciar | ESC: sair",
        GLUT_BITMAP_HELVETICA_12
    )

    if pausado and not game_over:
        desenhar_texto_2d(largura_janela // 2 - 45, altura_janela // 2, "PAUSADO", GLUT_BITMAP_TIMES_ROMAN_24)

    if game_over:
        desenhar_texto_2d(largura_janela // 2 - 70, altura_janela // 2 + 20, "GAME OVER", GLUT_BITMAP_TIMES_ROMAN_24)
        desenhar_texto_2d(largura_janela // 2 - 125, altura_janela // 2 - 12, "Pressione R para reiniciar", GLUT_BITMAP_HELVETICA_18)


def configurar_camera():
    rad = math.radians(angulo_camera)

    cam_x = math.sin(rad) * distancia_camera
    cam_z = math.cos(rad) * distancia_camera

    gluLookAt(
        cam_x, altura_camera, cam_z,
        0.0, 0.0, 0.0,
        0.0, 1.0, 0.0
    )


def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    configurar_camera()

    # Atualiza a luz depois da câmera
    glLightfv(GL_LIGHT0, GL_POSITION, [9.0, 18.0, 8.0, 1.0])

    desenhar_luz_visual()
    desenhar_chao()
    desenhar_grade_tabuleiro()
    desenhar_bordas()
    desenhar_obstaculos()
    desenhar_comida()
    desenhar_snake()
    desenhar_interface()

    glutSwapBuffers()


def gerar_obstaculos():
    global obstaculos

    obstaculos = []
    quantidade = 14

    while len(obstaculos) < quantidade:
        nova = (random.randint(2, colunas - 3), random.randint(2, linhas - 3))

        if nova in snake:
            continue

        if abs(nova[0] - 11) < 4 and abs(nova[1] - 11) < 4:
            continue

        if nova not in obstaculos:
            obstaculos.append(nova)


def gerar_comida():
    global comida

    while True:
        nova = (random.randint(0, colunas - 1), random.randint(0, linhas - 1))

        if nova not in snake and nova not in obstaculos:
            comida = nova
            break


def atualizar_jogo(valor):
    global snake
    global pontuacao
    global game_over
    global direcao
    global proxima_direcao
    global angulo_comida
    global pulsacao_comida

    angulo_comida += 4.0
    pulsacao_comida += 0.15

    if angulo_comida >= 360.0:
        angulo_comida -= 360.0

    if not game_over and not pausado:
        direcao = proxima_direcao

        cabeca_x, cabeca_z = snake[0]
        dx, dz = direcao
        nova_cabeca = (cabeca_x + dx, cabeca_z + dz)

        bateu_parede = (
            nova_cabeca[0] < 0 or
            nova_cabeca[0] >= colunas or
            nova_cabeca[1] < 0 or
            nova_cabeca[1] >= linhas
        )

        bateu_corpo = nova_cabeca in snake
        bateu_obstaculo = nova_cabeca in obstaculos

        if bateu_parede or bateu_corpo or bateu_obstaculo:
            game_over = True
        else:
            snake.insert(0, nova_cabeca)

            if nova_cabeca == comida:
                pontuacao += 10
                gerar_comida()
            else:
                snake.pop()

    glutPostRedisplay()
    glutTimerFunc(velocidade_ms, atualizar_jogo, 0)


def reiniciar_jogo():
    global snake
    global direcao
    global proxima_direcao
    global pontuacao
    global game_over
    global pausado

    snake = [(11, 11), (10, 11), (9, 11)]

    direcao = (1, 0)
    proxima_direcao = (1, 0)

    pontuacao = 0
    game_over = False
    pausado = False

    gerar_obstaculos()
    gerar_comida()


def teclado_especial(tecla, x, y):
    global proxima_direcao

    dx, dz = direcao

    if tecla == GLUT_KEY_UP and dz != 1:
        proxima_direcao = (0, -1)

    elif tecla == GLUT_KEY_DOWN and dz != -1:
        proxima_direcao = (0, 1)

    elif tecla == GLUT_KEY_LEFT and dx != 1:
        proxima_direcao = (-1, 0)

    elif tecla == GLUT_KEY_RIGHT and dx != -1:
        proxima_direcao = (1, 0)


def teclado(tecla, x, y):
    global pausado
    global angulo_camera
    global distancia_camera
    global mostrar_grade
    global mostrar_sombras

    if tecla == b'\x1b':
        try:
            glutLeaveMainLoop()
        except Exception:
            sys.exit()

    elif tecla == b'p' or tecla == b'P':
        if not game_over:
            pausado = not pausado

    elif tecla == b'r' or tecla == b'R':
        reiniciar_jogo()

    elif tecla == b'a' or tecla == b'A':
        angulo_camera -= 5.0

    elif tecla == b'd' or tecla == b'D':
        angulo_camera += 5.0

    elif tecla == b'w' or tecla == b'W':
        distancia_camera -= 1.0
        if distancia_camera < 18.0:
            distancia_camera = 18.0

    elif tecla == b's' or tecla == b'S':
        distancia_camera += 1.0
        if distancia_camera > 55.0:
            distancia_camera = 55.0

    elif tecla == b'g' or tecla == b'G':
        mostrar_grade = not mostrar_grade

    elif tecla == b't' or tecla == b'T':
        mostrar_sombras = not mostrar_sombras


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(largura_janela, altura_janela)
    glutInitWindowPosition(80, 50)
    glutCreateWindow(b"Trabalho Final - Snake 3D Melhorado")

    init()
    gerar_obstaculos()
    gerar_comida()

    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(teclado)
    glutSpecialFunc(teclado_especial)
    glutTimerFunc(velocidade_ms, atualizar_jogo, 0)

    glutMainLoop()


if __name__ == "__main__":
    main()