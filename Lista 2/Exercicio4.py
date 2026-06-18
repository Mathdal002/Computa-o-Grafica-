from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math

# Posição da bola
x_bola = 0.0
y_bola = 0.0

# Raio da bola
raio = 0.12

# Passo do movimento
passo = 0.05

# Ângulo de rotação visual da bola
angulo = 0.0


def desenhar_circulo(cx, cy, r, segmentos=100):
    glBegin(GL_POLYGON)
    for i in range(segmentos):
        theta = 2.0 * math.pi * i / segmentos
        x = cx + r * math.cos(theta)
        y = cy + r * math.sin(theta)
        glVertex2f(x, y)
    glEnd()


def desenhar_bola():
    global x_bola, y_bola, raio, angulo

    # Corpo da bola
    glColor3f(0.2, 0.4, 0.9)
    desenhar_circulo(x_bola, y_bola, raio)

    # Contorno da bola
    glColor3f(0.1, 0.1, 0.1)
    glLineWidth(2)
    glBegin(GL_LINE_LOOP)
    for i in range(100):
        theta = 2.0 * math.pi * i / 100
        x = x_bola + raio * math.cos(theta)
        y = y_bola + raio * math.sin(theta)
        glVertex2f(x, y)
    glEnd()

    # Linha interna para dar efeito de rolagem
    glPushMatrix()
    glTranslatef(x_bola, y_bola, 0.0)
    glRotatef(angulo, 0.0, 0.0, 1.0)

    glColor3f(1.0, 1.0, 1.0)
    glLineWidth(3)
    glBegin(GL_LINES)
    glVertex2f(-raio * 0.8, 0.0)
    glVertex2f(raio * 0.8, 0.0)
    glEnd()

    glPopMatrix()


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    desenhar_bola()
    glutSwapBuffers()


def special_keys(key, x, y):
    global x_bola, y_bola, angulo

    limite = 1.0 - raio

    if key == GLUT_KEY_RIGHT:
        x_bola += passo
        angulo -= 15
    elif key == GLUT_KEY_LEFT:
        x_bola -= passo
        angulo += 15
    elif key == GLUT_KEY_UP:
        y_bola += passo
        angulo -= 15
    elif key == GLUT_KEY_DOWN:
        y_bola -= passo
        angulo += 15

    # Limites da janela
    x_bola = max(-limite, min(limite, x_bola))
    y_bola = max(-limite, min(limite, y_bola))

    glutPostRedisplay()


def init():
    glClearColor(0.92, 0.92, 0.92, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1.0, 1.0, -1.0, 1.0)


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(700, 700)
    glutCreateWindow(b"Exercicio 4 - Bola rolando")

    init()
    glutDisplayFunc(display)
    glutSpecialFunc(special_keys)

    glutMainLoop()


if __name__ == "__main__":
    main()