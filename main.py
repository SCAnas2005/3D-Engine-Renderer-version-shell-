
from lib_math import *
import moteur_graphique as mg
import keyboard
import math
import time

camera = Camera(vec3(0,0,0), 0,0)

cube = [
    # Face avant (z = 1)
    Triangle3D(vec3(-0.5, -0.5, 1), vec3(-0.5, 0.5, 1), vec3(0.5, 0.5, 1)),
    Triangle3D(vec3(-0.5, -0.5, 1), vec3(0.5, 0.5, 1), vec3(0.5, -0.5, 1)),

    # Face arrière (z = -1)
    Triangle3D(vec3(0.5, -0.5, -1), vec3(0.5, 0.5, -1), vec3(-0.5, 0.5, -1)),
    Triangle3D(vec3(0.5, -0.5, -1), vec3(-0.5, 0.5, -1), vec3(-0.5, -0.5, -1)),

    # Face gauche (x = -0.5)
    Triangle3D(vec3(-0.5, -0.5, -1), vec3(-0.5, 0.5, -1), vec3(-0.5, 0.5, 1)),
    Triangle3D(vec3(-0.5, -0.5, -1), vec3(-0.5, 0.5, 1), vec3(-0.5, -0.5, 1)),

    # Face droite (x = 0.5)
    Triangle3D(vec3(0.5, -0.5, 1), vec3(0.5, 0.5, 1), vec3(0.5, 0.5, -1)),
    Triangle3D(vec3(0.5, -0.5, 1), vec3(0.5, 0.5, -1), vec3(0.5, -0.5, -1)),

    # Face haut (y = 0.5)
    Triangle3D(vec3(-0.5, 0.5, 1), vec3(-0.5, 0.5, -1), vec3(0.5, 0.5, -1)),
    Triangle3D(vec3(-0.5, 0.5, 1), vec3(0.5, 0.5, -1), vec3(0.5, 0.5, 1)),

    # Face bas (y = -0.5)
    Triangle3D(vec3(-0.5, -0.5, -1), vec3(-0.5, -0.5, 1), vec3(0.5, -0.5, 1)),
    Triangle3D(vec3(-0.5, -0.5, -1), vec3(0.5, -0.5, 1), vec3(0.5, -0.5, -1)),
]

lightSource = mg.LightSource(vec3(5,2,-1))

def inputs():
    if keyboard.is_pressed("up arrow"):
        if (camera.pitch>-math.pi/2):
            camera.pitch-=0.01*dt
    if keyboard.is_pressed("down arrow"):
        if (camera.pitch<math.pi/2):
            camera.pitch+=0.01*dt
    if (keyboard.is_pressed("right arrow")):
        camera.yaw+=0.01*dt
    if (keyboard.is_pressed("left arrow")):
        camera.yaw-=0.01*dt

    if keyboard.is_pressed("z"):
        camera.position += camera.getForwardDirection()*0.01*dt
    if keyboard.is_pressed("s"):
        camera.position -= camera.getForwardDirection()*0.01*dt
    if keyboard.is_pressed("d"):
        camera.position += camera.getRightDirection()*0.01*dt
    if keyboard.is_pressed("q"):
        camera.position -= camera.getRightDirection()*0.01*dt
    if keyboard.is_pressed("space"):
        camera.position.y+=0.01*dt
    if keyboard.is_pressed("shift"):
        camera.position.y-=0.01*dt

dt = 0
last = time.time()


obj = mg.loadObj("texte.obj")
while True:
    current = time.time()
    dt = (current-last)*100
    last = current

    mg.clear(" ")
    inputs()
    mg.putMesh(obj, camera, lightSource)
    mg.draw()