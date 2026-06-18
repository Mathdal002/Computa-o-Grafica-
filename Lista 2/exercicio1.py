from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *


pontos = []


def ler_pontos(nome_arquivo):
    lista = []
    with open(nome_arquivo, "r", encoding="utf-8") as arq:
        for linha in arq:
            linha = linha.strip()
            if linha:
                x, y = map(float, linha.split())
                lista.append((x, y))
    return lista


def desenhar_poligono(lado_x=0.0, preenchido=False):
    if preenchido:
        glBegin(GL_POLYGON)
    else:
        glBegin(GL_LINE_LOOP)

    for x, y in pontos:
        glVertex2f(x + lado_x, y)

    glEnd()


def desenhar_cauda(lado_x=0.0, preenchido=False):
    if preenchido:
        glBegin(GL_POLYGON)
    else:
        glBegin(GL_LINE_LOOP)

    glVertex2f(0.15 + lado_x, 0.50)
    glVertex2f(0.00 + lado_x, 0.65)
    glVertex2f(0.00 + lado_x, 0.35)

    glEnd()


def desenhar_olho(lado_x=0.0):
    glPointSize(8)
    glBegin(GL_POINTS)
    glVertex2f(0.72 + lado_x, 0.53)
    glEnd()


def desenhar_peixe(lado_x=0.0, preenchido=False):
    if preenchido:
        glColor3f(0.2, 0.6, 0.9)
    else:
        glColor3f(0.0, 0.0, 0.0)

    desenhar_poligono(lado_x, preenchido)
    desenhar_cauda(lado_x, preenchido)

    glColor3f(0.0, 0.0, 0.0)
    desenhar_olho(lado_x)


def display():
    glClear(GL_COLOR_BUFFER_BIT)

    # peixe sem preenchimento à esquerda
    desenhar_peixe(lado_x=-0.95, preenchido=False)

    # peixe preenchido à direita
    desenhar_peixe(lado_x=0.10, preenchido=True)

    glutSwapBuffers()


def init():
    global pontos
    glClearColor(1.0, 1.0, 1.0, 1.0)

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1.0, 1.0, 0.0, 1.0)

    pontos = ler_pontos("pontos_peixe.txt")


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(900, 400)
    glutCreateWindow(b"Exercicio 1 - Animal com e sem preenchimento")

    init()
    glutDisplayFunc(display)

    glutMainLoop()


if __name__ == "__main__":
    main()