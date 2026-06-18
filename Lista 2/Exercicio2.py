from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *

indice_cor = 0

paletas = [
    [(0.9, 0.2, 0.2), (0.2, 0.6, 0.9), (0.2, 0.8, 0.3)],
    [(0.9, 0.6, 0.1), (0.6, 0.3, 0.9), (0.1, 0.7, 0.7)],
    [(0.8, 0.1, 0.5), (0.3, 0.8, 0.9), (0.9, 0.3, 0.2)],
    [(0.2, 0.2, 0.2), (0.5, 0.1, 0.8), (0.1, 0.5, 0.2)]
]


def retangulo(x1, y1, x2, y2):
    glBegin(GL_POLYGON)
    glVertex2f(x1, y1)
    glVertex2f(x2, y1)
    glVertex2f(x2, y2)
    glVertex2f(x1, y2)
    glEnd()


def triangulo(x1, y1, x2, y2, x3, y3):
    glBegin(GL_POLYGON)
    glVertex2f(x1, y1)
    glVertex2f(x2, y2)
    glVertex2f(x3, y3)
    glEnd()


def desenhar_letra_m(x, y, cor):
    glColor3f(*cor)

    # barra esquerda
    retangulo(x, y, x + 0.08, y + 0.5)

    # barra direita
    retangulo(x + 0.32, y, x + 0.40, y + 0.5)

    # parte inclinada esquerda
    triangulo(x + 0.08, y + 0.5, x + 0.16, y + 0.22, x + 0.20, y + 0.5)

    # parte inclinada direita
    triangulo(x + 0.20, y + 0.5, x + 0.24, y + 0.22, x + 0.32, y + 0.5)

    # ligação central
    retangulo(x + 0.15, y + 0.22, x + 0.25, y + 0.30)


def desenhar_letra_a(x, y, cor):
    glColor3f(*cor)

    # lado esquerdo
    triangulo(x, y, x + 0.10, y + 0.5, x + 0.18, y)

    # lado direito
    triangulo(x + 0.18, y, x + 0.26, y + 0.5, x + 0.36, y)

    # barra do meio
    retangulo(x + 0.09, y + 0.20, x + 0.27, y + 0.28)


def desenhar_letra_r(x, y, cor):
    glColor3f(*cor)

    # barra vertical
    retangulo(x, y, x + 0.08, y + 0.5)

    # parte de cima
    retangulo(x + 0.08, y + 0.34, x + 0.24, y + 0.5)

    # lado direito da "barriga"
    retangulo(x + 0.20, y + 0.22, x + 0.28, y + 0.42)

    # barra do meio
    retangulo(x + 0.08, y + 0.20, x + 0.22, y + 0.28)

    # perna diagonal
    triangulo(x + 0.08, y + 0.20, x + 0.30, y, x + 0.18, y + 0.20)


def display():
    glClear(GL_COLOR_BUFFER_BIT)

    cores = paletas[indice_cor]

    desenhar_letra_m(-0.85, -0.25, cores[0])
    desenhar_letra_a(-0.25, -0.25, cores[1])
    desenhar_letra_r(0.30, -0.25, cores[2])

    glutSwapBuffers()


def teclado(tecla, x, y):
    global indice_cor
    indice_cor = (indice_cor + 1) % len(paletas)
    glutPostRedisplay()


def mouse(botao, estado, x, y):
    global indice_cor
    if estado == GLUT_DOWN:
        indice_cor = (indice_cor + 1) % len(paletas)
        glutPostRedisplay()


def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1.0, 1.0, -1.0, 1.0)


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(900, 500)
    glutCreateWindow(b"Exercicio 2 - Palavra com cores alternadas")

    init()
    glutDisplayFunc(display)
    glutKeyboardFunc(teclado)
    glutMouseFunc(mouse)

    glutMainLoop()


if __name__ == "__main__":
    main()