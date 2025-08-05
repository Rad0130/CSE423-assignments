from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import random

W_Width, W_Height = 500,500
balls=[]
speed = 0.09
change_speed= 1.0
ball_size = 5
# create_new = False
blink=False
visible=True
last_time=0
interval=150 ##500 ms
paused=False

def convert_coordinate(x,y):
    global W_Width, W_Height
    a = x - (W_Width/2)
    b = (W_Height/2) - y 
    return a,b

def draw_points(x, y, s):
    for ball in range(len(balls)):    
        glPointSize(ball[4]) #pixel size. by default 1 thake
        glBegin(GL_POINTS)
        if blink and not visible:
            glColor3f(0.0, 0.0, 0.0) #blink - background black
        else:
            glColor3f(*ball[5])
        glVertex2f(x,y) #jekhane show korbe pixel
        glEnd()

def keyboardListener(key, x, y):

    global paused

    if key==b' ':
        paused=not paused
        print("Paused" if paused else "Resumed")

    glutPostRedisplay()

def specialKeyListener(key, x, y):
    global change_speed
    if key==GLUT_KEY_UP:
        change_speed *= 1.2
        print("Speed Increased")
    if key== GLUT_KEY_DOWN:		#// up arrow key
        change_speed /= 1.2
        print("Speed Decreased")
    glutPostRedisplay()
    

def mouseListener(button, state, x, y):	#/#/x, y is the x-y of the screen (2D)
    global balls,blink,last_time
    if button==GLUT_RIGHT_BUTTON:
        if(state == GLUT_DOWN):    #// 2 times?? in ONE click? -- solution is checking DOWn or UP
            print(x,y)
            c_X, c_y = convert_coordinate(x,y)

            #set the ball in random diagonal direction
            balldx=random.choice([-1, 1])*speed
            balldy=random.choice([-1, 1])*speed

            balls.append([c_X,c_y,balldx,balldy,ball_size,(random.random(),random.random(),random.random())])
    elif button==GLUT_LEFT_BUTTON:
        if (state==GLUT_DOWN):
            blink=not blink
            last_time=glutGet(GLUT_ELAPSED_TIME) #Reset time

    glutPostRedisplay()


def display():
    #//clear the display
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glClearColor(0,0,0,0);	#//color black
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    #//load the correct matrix -- MODEL-VIEW matrix
    glMatrixMode(GL_MODELVIEW)
    #//initialize the matrix
    glLoadIdentity()
    #//now give three info
    #//1. where is the camera (viewer)?
    #//2. where is the camera looking?
    #//3. Which direction is the camera's UP direction?
    gluLookAt(0,0,200,	0,0,0,	0,1,0)
    glMatrixMode(GL_MODELVIEW)


    for ball in balls:
        glPointSize(ball[4])
        glBegin(GL_POINTS)
        if blink and not visible:
            glColor3f(0.0, 0.0, 0.0)
        else:
            glColor3f(*ball[5])  #real color
        glVertex2f(ball[0], ball[1])  # x, y
        glEnd()

    glutSwapBuffers()


def animate():
    #//codes for any changes in Models, Camera
    glutPostRedisplay()
    global balls, visible, last_time

    if paused:
        return 
    #for balls
    for ball in balls:
        ball[0]+=ball[2]*change_speed
        ball[1]+=ball[3]*change_speed

        #bounce back
        if ball[0]<-250 or ball[0]>250:
            ball[2]*=-1
        elif ball[1]<-250 or ball[1]>250:
            ball[3]*=-1

    #for blink
    if blink:
        Current_time=glutGet(GLUT_ELAPSED_TIME)
        if Current_time-last_time>=interval:
            visible = not visible
            last_time=Current_time

    glutPostRedisplay()

def init():
    #//clear the screen
    glClearColor(0,0,0,0)
    #//load the PROJECTION matrix
    glMatrixMode(GL_PROJECTION)
    #//initialize the matrix
    glLoadIdentity()
    #//give PERSPECTIVE parameters
    gluPerspective(104,	1,	1,	1000.0)
    # **(important)**aspect ratio that determines the field of view in the X direction (horizontally). The bigger this angle is, the more you can see of the world - but at the same time, the objects you can see will become smaller.
    #//near distance
    #//far distance


glutInit()
glutInitWindowSize(W_Width, W_Height)
glutInitWindowPosition(0, 0)
glutInitDisplayMode(GLUT_DEPTH | GLUT_DOUBLE | GLUT_RGB) #	//Depth, Double buffer, RGB color

# glutCreateWindow("My OpenGL Program")
wind = glutCreateWindow(b"OpenGL Coding Practice")
init()

glutDisplayFunc(display)	#display callback function
glutIdleFunc(animate)	#what you want to do in the idle time (when no drawing is occuring)

glutKeyboardFunc(keyboardListener)
glutSpecialFunc(specialKeyListener)
glutMouseFunc(mouseListener)

glutMainLoop()		#The main loop of OpenGL