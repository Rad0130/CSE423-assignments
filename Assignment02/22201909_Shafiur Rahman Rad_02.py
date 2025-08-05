from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
from OpenGL.GLUT import GLUT_BITMAP_HELVETICA_18

import random

W_Width, W_Height = 800,600

catcher_width=200
catcher_height=15
diamonds=[]
catcher_lr=0
diamond_speed=0.2
diamond_interval=50
frame=0
score=0
Gameover=False
paused=False

def zone_finder(x1,y1,x2,y2):
    dx=x2-x1
    dy=y2-y1

    if abs(dx)>=abs(dy):
        if dx>=0 and dy>=0:
            return 0
        elif dx>=0 and dy<0:
            return 7
        elif dx<0 and dy>=0:
            return 3
        else:
            return 4
    else:
        if dx>=0 and dy>=0:
            return 1
        elif dx>=0 and dy<0:
            return 6
        elif dx<0 and dy>=0:
            return 2
        else:
            return 5

def convert_to_zone0(z,x,y):
    if z==0:
        return x,y
    elif z==1:
        return y,x
    elif z==2:
        return y,-x
    elif z==3:
        return -x,y
    elif z==4:
        return -x,-y
    elif z==5:
        return -y,-x
    elif z==6:
        return -y,x
    else:
        return x,-y

def back_to_zone0(z,x,y):
    if z==0:
        return x,y
    elif z==1:
        return y,x
    elif z==2:
        return -y,x
    elif z==3:
        return -x,y
    elif z==4:
        return -x,-y
    elif z==5:
        return -y,-x
    elif z==6:
        return y,-x
    elif z==7:
        return x,-y
    
def point(x,y):
    glBegin(GL_POINTS)
    glVertex2f(x,y)
    glEnd()

def draw_line(x1,y1,x2,y2):
    zone=zone_finder(x1,y1,x2,y2)
    x1,y1=convert_to_zone0(zone,x1,y1)
    x2,y2=convert_to_zone0(zone,x2,y2)

    if x1 > x2:
        x1,x2 = x2, x1
        y1,y2 = y2, y1

    dx=x2-x1
    dy=y2-y1
    d=2*dy-dx
    dE=2*dy
    dNE=2*dy-2*dx

    x=x1
    y=y1

    glBegin(GL_POINTS)
    while x<=x2:
        plot_x,plot_y=back_to_zone0(zone,x,y)
        glVertex2f(plot_x,plot_y)

        if d>0:
            d+=dNE
            y+=1
        else:
            d+=dE
        x+=1
    glEnd()

def catcher():
    global catcher_lr,Gameover
    center_x = 0
    bottom_y = -295
    top_y = bottom_y + catcher_height

    base_half = catcher_width // 2
    top_half = base_half - 20

    # corner_bottom
    left_bottom = catcher_lr - base_half
    right_bottom = catcher_lr + base_half

    # corner_top
    left_top = catcher_lr - top_half
    right_top = catcher_lr + top_half

    if not Gameover:
        glColor3f(1.0, 1.0, 1.0)
    else:
        glColor3f(1.0,0.0,0.0)

    # upper and down line
    draw_line(left_top-20, top_y, right_top+20, top_y)
    draw_line(left_bottom+20, bottom_y, right_bottom-20, bottom_y)

    # left and right sides
    draw_line(left_bottom+20, bottom_y, left_top-20, top_y)
    draw_line(right_bottom-20, bottom_y, right_top+20, top_y)

def arrow():
    glColor3f(0.0, 0.0, 1.0)
    draw_line(-325,270,-375,270)
    draw_line(-348,285,-375,270)
    draw_line(-348,252,-375,270)

def cross():
    glColor3f(1.0, 0.0, 0.0)
    draw_line(330,252,375,285)
    draw_line(375,252,330,285)

def resume():
    global paused
    if paused:
        glColor3f(1.0, 0.925, 0.545)
        draw_line(-20, 252, -20, 285)
        draw_line(-20, 285, 20, 270)
        draw_line(20, 270, -20, 252)

    else:
        glColor3f(1.0, 0.925, 0.545)
        draw_line(-10,252,-10,285)
        draw_line(10,252,10,285)

def diamond():
    x=random.randint(-350,350)
    y=300
    color=(random.random(),random.random(),random.random())
    diamonds.append([x,y,color])

def if_catch(diamond):
    dx=abs(diamond[0]-catcher_lr)
    dy=abs(diamond[1]+295)
    return dx<=catcher_width//2 and dy<=15

def diamond_pos():
    global diamonds,score,Gameover,diamond_speed

    if diamonds and not Gameover:
        diamonds[0][1]-=diamond_speed

        if if_catch(diamonds[0]):
            score+=1
            print(f"Score: {score}")
            diamond_speed+=0.01
            diamonds.pop(0)
            diamond()
        elif diamonds[0][1]<=-300:
            diamonds.pop(0)
            print(f"Game Over! Score: {score}")
            Gameover=True
    elif not Gameover:
        diamond()

def draw_diamonds(x,y,color):
    size=20
    glColor3f(*color)
    draw_line(x,y+size,x+size,y)
    draw_line(x+size,y,x,y-size)
    draw_line(x,y-size,x-size,y)
    draw_line(x-size, y, x,y+size)

def x_key(key,x,y):
    global catcher_lr,paused,Gameover
    if not paused and not Gameover:
        if key==GLUT_KEY_LEFT:
            catcher_lr-=20
        elif key==GLUT_KEY_RIGHT:
            catcher_lr+=20

def mouse(button, state, x, y):
    global catcher_lr, Gameover,score, diamonds, W_Height, W_Width, diamond_speed, paused
    
    if state == GLUT_DOWN:
        W_Width,W_Height= glutGet(GLUT_WINDOW_WIDTH), glutGet(GLUT_WINDOW_HEIGHT)
        region_x = (x - W_Width / 2) / (W_Width / 2) * 400
        region_y = (W_Height / 2 - y) / (W_Height / 2) * 300

        #resume arrow
        if -375 <= region_x <= -325 and 252 <= region_y <=285:
            diamond_speed = 0.2
            print("Starting Over")
            Gameover = False
            score = 0
            diamonds.clear()
            catcher_lr = 0
            diamond_pos()

        #play/Pause
        elif -10<=region_x<=10 and 252<=region_y<=285:
            if not Gameover:
                paused = not paused 

        elif 330<=region_x<=375 and 252<=region_y<=285:
            print(f"Goodbye! Score: {score}")
            glutLeaveMainLoop()


def display():
    global frame,paused
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glClearColor(0, 0, 0, 0)
    glLoadIdentity()

    # No gluLookAt here — it's unnecessary for 2D
    # Use glOrtho once and remove gluLookAt
    glLoadIdentity()
    gluOrtho2D(-400, 400, -300, 300)  # Center at (0,0), matches your axis drawing

    arrow()
    cross()
    resume()
    catcher()

    for i in diamonds:
        draw_diamonds(i[0],i[1],i[2])

    frame+=1
    global Gameover
    if not Gameover and not paused:
        diamond_pos()
    glutPostRedisplay()
    glutSwapBuffers()

def init():
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glPointSize(2.0)


glutInit()
glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGBA | GLUT_DEPTH)
# glutInitDisplayMode(GLUT_RGBA | GLUT_DOUBLE)
glutInitWindowSize(600, 700) #window size
glutInitWindowPosition(0, 0)
glutCreateWindow(b"Catch the Diamonds!") #window name
glutSpecialFunc(x_key)
glutDisplayFunc(display)
glutMouseFunc(mouse)
init()
glutMainLoop()		#The main loop of OpenGL
