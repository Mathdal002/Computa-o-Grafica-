from OpenGL.GL import *
from OpenGL.GLU import *
from OpenGL.GLUT import *
import math

# velocidade atual
velocidade = 0

# limites
vel_min = 0
vel_max = 180


def desenhar_texto(x, y, texto):
    glRasterPos2f(x, y)
    for c in texto:
        glutBitmapCharacter(GLUT_BITMAP_HELVETICA_18, ord(c))


def desenhar_arco(cx, cy, raio, ang_inicio, ang_fim, segmentos=100):
    glBegin(GL_LINE_STRIP)
    for i in range(segmentos + 1):
        t = i / segmentos
        ang = math.radians(ang_inicio + (ang_fim - ang_inicio) * t)
        x = cx + raio * math.cos(ang)
        y = cy + raio * math.sin(ang)
        glVertex2f(x, y)
    glEnd()


def desenhar_velocimetro():
    global velocidade

    cx, cy = 0.0, -0.2
    raio = 0.7

    # arco externo
    glColor3f(0.0, 0.0, 0.0)
    glLineWidth(3)
    desenhar_arco(cx, cy, raio, 180, 0)

    # marcações
    for v in range(0, 181, 20):
        ang = math.radians(180 - (v / 180) * 180)

        x1 = cx + (raio - 0.02) * math.cos(ang)
        y1 = cy + (raio - 0.02) * math.sin(ang)

        x2 = cx + (raio - 0.10) * math.cos(ang)
        y2 = cy + (raio - 0.10) * math.sin(ang)

        glBegin(GL_LINES)
        glVertex2f(x1, y1)
        glVertex2f(x2, y2)
        glEnd()

        xt = cx + (raio - 0.18) * math.cos(ang)
        yt = cy + (raio - 0.18) * math.sin(ang)
        desenhar_texto(xt - 0.03, yt - 0.02, str(v))

    # ponteiro
    ang_ponteiro = math.radians(180 - (velocidade / 180) * 180)
    px = cx + (raio - 0.15) * math.cos(ang_ponteiro)
    py = cy + (raio - 0.15) * math.sin(ang_ponteiro)

    glColor3f(1.0, 0.0, 0.0)
    glLineWidth(4)
    glBegin(GL_LINES)
    glVertex2f(cx, cy)
    glVertex2f(px, py)
    glEnd()

    # centro do ponteiro
    glPointSize(10)
    glBegin(GL_POINTS)
    glVertex2f(cx, cy)
    glEnd()

    # texto da velocidade
    glColor3f(0.0, 0.0, 0.0)
    desenhar_texto(-0.10, -0.55, f"{velocidade} km/h")


def display():
    glClear(GL_COLOR_BUFFER_BIT)
    desenhar_velocimetro()
    glutSwapBuffers()


def mouse(botao, estado, x, y):
    global velocidade

    if botao == GLUT_LEFT_BUTTON and estado == GLUT_DOWN:
        largura = glutGet(GLUT_WINDOW_WIDTH)

        if x > largura // 2:
            velocidade += 10
        else:
            velocidade -= 10

        if velocidade < vel_min:
            velocidade = vel_min
        if velocidade > vel_max:
            velocidade = vel_max

        glutPostRedisplay()


def init():
    glClearColor(1.0, 1.0, 1.0, 1.0)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-1.0, 1.0, -1.0, 1.0)


def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB)
    glutInitWindowSize(800, 500)
    glutCreateWindow(b"Exercicio 3 - Medidor de Velocidade")

    init()
    glutDisplayFunc(display)
    glutMouseFunc(mouse)

    glutMainLoop()


if __name__ == "__main__":
    main()