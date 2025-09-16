from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random 
import math

angle = 90 # in degrees, negative = leftward rain, 0 = vertical, positive = rightward

skycolor = 0.0  # 0 = darkest (night), 1 = brightest (day)

def ground():

    glColor3f(0.5, 0.3, 0.0)
    for y in range(0, 350, 1):  # from bottom to top
        glBegin(GL_LINES)
        glVertex2d(0, y)
        glVertex2d(600.5, y)
        glEnd()

    glBegin(GL_LINES)
    # bottom line
    glVertex2d(0, 0)
    glVertex2d(0, 600.5)
    
    # right line
    glVertex2d(0, 0)
    glVertex2d(0, 350.5)
    
    # left line
    glVertex2d(0, 350.5)
    glVertex2d(350.5, 350.5)
    
    # top line
    glVertex2d(0, 350.5)
    glVertex2d(600, 350.5)
    glEnd()


def sky():
    global skycolor

    bright = int(skycolor * 10)  # 0 to 10
    color_range = [
        (0.0,0.0,0.0),   
        (0.1, 0.1, 0.1),
        (0.2, 0.2, 0.2),
        (0.3, 0.3, 0.3),
        (0.4, 0.4, 0.4),
        (0.5, 0.5, 0.5),
        (0.6, 0.6, 0.6),
        (0.7, 0.7, 0.7),
        (0.8, 0.8, 0.8),
        (0.9, 0.9, 0.9),
        (1,1,1)            

    ]

    r, g, b = color_range[min(bright, len(color_range) - 1)]
    glColor3f(r, g, b)

    for y in range(600, 350, -1):
        glBegin(GL_LINES)
        glVertex2d(0, y)
        glVertex2d(600, y)
        glEnd()

    # Draw sky borders
    glBegin(GL_LINES)
    # Bottom
    glVertex2d(0, 350.5)
    glVertex2d(600, 350.5)
    # Right
    glVertex2d(600, 350.5)
    glVertex2d(600, 600.5)
    # Left
    glVertex2d(0, 350.5)
    glVertex2d(0, 600.5)
    # Top
    glVertex2d(0, 600.5)
    glVertex2d(600, 600.5)
    glEnd()

def keyboard(key, x, y):
    global skycolor

    if key == b'd':  
        if skycolor < 1.0:
            skycolor += 0.05
            if skycolor > 1.0:
                skycolor = 1.0
    elif key == b'n':  
        if skycolor > 0.0:
            skycolor -= 0.05
            if skycolor < 0.0:
                skycolor = 0.0

    glutPostRedisplay()



def bg():
    # glClear(GL_COLOR_BUFFER_BIT)
    glBegin(GL_LINES)
    glVertex2d(0, 350.5)
    glVertex2d(600.0, 350.5)
    glEnd()

    glBegin(GL_TRIANGLES) #order of coordinate  = anticlockwise
    glColor3f(0, 1.0, 0.0)
    glVertex2d(0, 350.5)
    glColor3f(0, 1.0, 0.0)
    glVertex2d(100,350.5)
    glColor3f(1, 1.0, 1.0)
    glVertex2d(50,500)
    glEnd()

    glBegin(GL_TRIANGLES) #order of coordinate  = anticlockwise
    glColor3f(0, 1.0, 0.0)
    glVertex2d(0+100, 350.5)
    glColor3f(0, 1.0, 0.0)
    glVertex2d(100+100,350.5)
    glColor3f(1, 1.0, 1.0)
    glVertex2d(50+100,500)
    glEnd()

    glBegin(GL_TRIANGLES) #order of coordinate  = anticlockwise
    glColor3f(0, 1.0, 0.0)
    glVertex2d(0+200, 350.5)
    glColor3f(0, 1.0, 0.0)
    glVertex2d(100+200,350.5)
    glColor3f(1, 1.0, 1.0)
    glVertex2d(50+200,500)
    glEnd()

    glBegin(GL_TRIANGLES) #order of coordinate  = anticlockwise
    glColor3f(0, 1.0, 0.0)
    glVertex2d(0+300, 350.5)
    glColor3f(0, 1.0, 0.0)
    glVertex2d(100+300,350.5)
    glColor3f(1, 1.0, 1.0)
    glVertex2d(50+300,500)
    glEnd()

    glBegin(GL_TRIANGLES) #order of coordinate  = anticlockwise
    glColor3f(0, 1.0, 0.0)
    glVertex2d(0+400, 350.5)
    glColor3f(0, 1.0, 0.0)
    glVertex2d(100+400,350.5)
    glColor3f(1, 1.0, 1.0)
    glVertex2d(50+400,500)
    glEnd()

    glBegin(GL_TRIANGLES) #order of coordinate  = anticlockwise
    glColor3f(0, 1.0, 0.0)
    glVertex2d(0+500, 350.5)
    glColor3f(0, 1.0, 0.0)
    glVertex2d(100+500,350.5)
    glColor3f(1, 1.0, 1.0)
    glVertex2d(50+500,500)
    glEnd()





def house():
    # glClear(GL_COLOR_BUFFER_BIT)
    glColor3f(1,1,1)
    for y in range(101, 351, 1):  
        glBegin(GL_LINES)
        glVertex2d(150, y)
        glVertex2d(500.5, y)
        glEnd()

    # Fill left window
    glColor3f(0.2, 0.6, 1.0)
    for y in range(251, 301, 1):
        glBegin(GL_LINES)
        glVertex2d(200, y)
        glVertex2d(270.5, y)
        glEnd()

    # Fill right window
    for y in range(251, 301, 1):
        glBegin(GL_LINES)
        glVertex2d(379.5, y)
        glVertex2d(450.0, y)
        glEnd()

    # Fill door 
    glColor3f(0.2, 0.6, 1.0)
    for y in range(101, 231, 1):
        glBegin(GL_LINES)
        glVertex2d(290, y)
        glVertex2d(360.5, y)
        glEnd()

        

    
    glColor3f(0.0, 0.0, 0.0)  # white color

    glBegin(GL_LINES)

    # house
    glVertex2d(150, 350.5)   # upper start of the line
    glVertex2d(500.5, 350.5)   # upper end of the line

    glVertex2d(150, 100.5)   # bottom start of the line
    glVertex2d(500.5, 100.5)   # bottom end of the line

    glVertex2d(150, 100.5)   # left start of the line
    glVertex2d(150, 350.5)   # left end of the line

    glVertex2d(500, 350.5)   # right start of the line
    glVertex2d(500.5,100.5)   # right end of the line

    # window left
    glVertex2d(200, 300.5)   # upper start of the line
    glVertex2d(270.5, 300.5)   # upper end of the line

    glVertex2d(200, 250.5)   # bottom start of the line
    glVertex2d(270.5, 250.5)   # bottom end of the line

    glVertex2d(200, 300.5)   # left start of the line
    glVertex2d(200, 250.5)   # left end of the line

    glVertex2d(270.5, 300.5)   # right start of the line
    glVertex2d(270.5, 250.5)   # right end of the line


    # window right
    glVertex2d(200+179.5, 300.5)   # upper start of the line
    glVertex2d(270.5+179.5, 300.5)   # upper end of the line

    glVertex2d(200+179.5, 250.5)   # bottom start of the line
    glVertex2d(270.5+179.5, 250.5)   # bottom end of the line

    glVertex2d(200+179.5, 300.5)   # left start of the line
    glVertex2d(200+179.5, 250.5)   # left end of the line

    glVertex2d(270.5+179.5, 300.5)   # right start of the line
    glVertex2d(270.5+179.5, 250.5)   # right end of the line


    # door
    glVertex2d(290, 230.5)   # upper start of the line
    glVertex2d(360.5, 230.5)   # upper end of the line

    glVertex2d(290, 100.5)   # left start of the line
    glVertex2d(290, 230.5)   # left end of the line

    glVertex2d(360.5, 100.5)   # right start of the line
    glVertex2d(360.5, 230.5)   # right end of the line
    
    glEnd()


    #ROOF
    
    glBegin(GL_TRIANGLES) #order of coordinate  = anticlockwise
    glColor3f(0.9, 0.0, 0.9)
    glVertex2d(150, 350.5)
    glColor3f(0.9, 0.0, 0.9)
    glVertex2d(500.5, 350.5)
    glColor3f(255, 0.9, 127)
    glVertex2d(325.25,450)
    glEnd()


def rain():
    global angle

    glColor3f(0,0,0)


    rad = math.radians(angle)
    dirx = 50 * math.cos(rad) #length of rain line = 50
    diry = 50 * math.sin(rad)

    for i in range(30):
        X_R = random.randint(0, 600)
        Y_R = random.randint(0, 600)

        # Skip rain over the house
        if 150 <= X_R <= 500 and 150 <= Y_R <= 350:
            continue

        glBegin(GL_LINES)
        glVertex2d(X_R, Y_R)
        glVertex2d(X_R + dirx, Y_R + diry)
        glEnd()


def specialKeyListener(key, x, y):
    global angle

    # if key == GLUT_KEY_LEFT:
    #     angle = max(360-45, angle - 5) 

    if key == GLUT_KEY_RIGHT:
        if 45<=angle<=135:
            angle -= 2 # min(-45, angle - 5) 


    elif key == GLUT_KEY_LEFT:
        if 135>=angle>=45:
            angle +=2 # max(45, angle + 5)
    elif key == GLUT_KEY_DOWN:
        angle = 90


def draw():
    glClear(GL_COLOR_BUFFER_BIT)
    sky()
    bg()
    ground()
    house()
    rain()
    glFlush()


def init():
    glClearColor(1.0, 1.0, 1.0, 1.0) #Sets the background color for the window (r,g,b,opacity)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()   #Resets the current matrix to the identity matrix (like clearing settings).
    gluOrtho2D(0.0, 600.0, 0.0, 600.0)  # Match window size


# Main
glutInit()   #Initializes the GLUT library.
glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
glutInitWindowSize(1080, 1440)
glutCreateWindow(b"Rain and House Scene")
init()
glutSpecialFunc(specialKeyListener)
glutKeyboardFunc(keyboard)


glutDisplayFunc(draw)  #Registers the main drawing function. Any time the screen needs to update, GLUT calls your draw() function to render the scene.
glutIdleFunc(draw)  #drawing continuously
glutMainLoop() #Starts the main loop of the program. GLUT now waits for events (like key presses, redraw requests).







