import turtle
import time
import ctypes
import math
import os
import PIL.Image

user32 = ctypes.windll.user32
user32.SetProcessDPIAware()
dpi = user32.GetDpiForSystem()

t = turtle.Turtle()
SCALE = 0.4
HIDE_TURTLE = True
CM_IN_PIXELS = dpi / 2.54 * SCALE
PLANE_SPIKY_MARKER = 0.5
TEMP = os.getenv("TEMP")

turtle.tracer(0, 0)
turtle.colormode(255)

def draw_plane(max_x, max_y):
    t.up()
    t.goto(0, 0)
    t.down()
    for i in range(max_x):
        t.forward(1 * CM_IN_PIXELS)
        t.left(90)
        t.forward(PLANE_SPIKY_MARKER * CM_IN_PIXELS)
        t.write(str(i + 1))
        t.backward(PLANE_SPIKY_MARKER * CM_IN_PIXELS)
        t.right(90)
    t.backward(max_x * CM_IN_PIXELS)
    for i in range(max_x):
        t.backward(1 * CM_IN_PIXELS)
        t.right(90)
        t.backward(PLANE_SPIKY_MARKER * CM_IN_PIXELS)
        t.write("-" + str(i + 1))
        t.forward(PLANE_SPIKY_MARKER * CM_IN_PIXELS)
        t.left(90)
    t.up()
    t.goto(0, 0)
    t.down()
    t.setheading(90)
    for i in range(max_y):
        t.forward(1 * CM_IN_PIXELS)
        t.right(90)
        t.forward(PLANE_SPIKY_MARKER * CM_IN_PIXELS)
        t.write(str(i + 1))
        t.backward(PLANE_SPIKY_MARKER * CM_IN_PIXELS)
        t.left(90)
    t.backward(max_y * CM_IN_PIXELS)
    for i in range(max_y):
        t.backward(1 * CM_IN_PIXELS)
        t.right(90)
        t.forward(PLANE_SPIKY_MARKER * CM_IN_PIXELS)
        t.write("-" + str(i + 1))
        t.backward(PLANE_SPIKY_MARKER * CM_IN_PIXELS)
        t.left(90)

def draw_rect(x1, y1, x2, y2, rgb_color: tuple = (255, 0, 0)):
    t.color(rgb_color[0], rgb_color[1], rgb_color[2])
    x1, y1, x2, y2 = x1 * CM_IN_PIXELS, y1 * CM_IN_PIXELS, x2 * CM_IN_PIXELS, y2 * CM_IN_PIXELS
    t.up()
    t.goto(x1, y1)
    a = t.towards(x2, y2)
    dist = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    t.down()
    t.setheading(a)
    t.forward(dist)

def save():
    T = int(time.time())
    ps_save = f"{TEMP}\\{T}.ps"
    screen = t.getscreen()
    canvas = screen.getcanvas()
    canvas.postscript(file=ps_save)
    try:
        img = PIL.Image.open(ps_save)
        img.load()
        img.save(ps_save[:-3] + ".png")
    except:
        pass

def graph_func(f, start, finish, step=0.1):
    x = start
    last_x = None
    last_y = None
    while x <= finish:
        y = f(x)
        if last_x is not None:
            draw_rect(last_x, last_y, x, y)
        last_x = x
        last_y = y
        x += step

def func(x):
    return x ** 4

def main():
    if HIDE_TURTLE:
        t.hideturtle()
    draw_plane(30, 30)
    graph_func(func, -3, 3, 0.1)
    turtle.update()
    turtle.done()
    time.sleep(9999999)

if __name__ == "__main__":
    main()
