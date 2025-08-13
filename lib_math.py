
from math import cos, sin, sqrt
import settings as s

class vec2:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __add__(self, v):
        return vec2(self.x+v.x, self.y+v.y)
    def __sub__(self, v):
        return vec2(self.x-v.x, self.y-v.y)

    def __mul__(self, s):
        return vec2(self.x*s, self.y*s)
    def __truediv__(self, s):
        return vec2(self.x/s, self.y/s)
    
    __radd__ = __add__
    __rmul__ = __mul__

    def __str__(self):
        return f"({self.x}, {self.y})"

    def toScreen(self):
        ratio_screen = (s.height/s.width)
        ratio_pixel = (29/13)
        x = (ratio_pixel*ratio_screen*self.x+1)/2*s.width
        y = (-self.y+1)/2*s.height
        return vec2(x, y)

class Triangle2D:
    def __init__(self, p1:vec2,p2:vec2,p3:vec2):
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

    def toScreen(self):
        return Triangle2D(self.p1.toScreen(), self.p2.toScreen(), self.p3.toScreen())
    
    def __str__(self) -> str:
        return f"p1:{self.p1}, p2:{self.p2}, p3:{self.p3}"
    





class vec3:
    def __init__(self, x, y, z):
        self.x = x
        self.y = y
        self.z = z


    def __add__(self, v):
        return vec3(self.x+v.x, self.y+v.y, self.z+v.z)
    def __sub__(self, v):
        return vec3(self.x-v.x, self.y-v.y, self.z-v.z)

    def __mul__(self, s):
        return vec3(self.x*s, self.y*s, self.z*s)
    def __truediv__(self, s):
        return vec3(self.x/s, self.y/s, self.z/s)
    
    __radd__ = __add__
    __rsub__ = __sub__
    __rmul__ = __mul__

    def __str__(self):
        return f"({self.x}, {self.y}, {self.z})"
    def __repr__(self) -> str:
        return self.__str__()

    def projection(self, focal=1):
        return focal*vec2(self.x, self.y)/self.z
    
    def rotationX(self, pitch):
        y1 = cos(pitch)*self.y-sin(pitch)*self.z
        z1 = sin(pitch)*self.y+cos(pitch)*self.z
        return vec3(self.x, y1, z1)

    def rotationY(self, yaw):
        x1 = cos(yaw)*self.x+sin(yaw)*self.z
        z1 = -sin(yaw)*self.x+cos(yaw)*self.z
        return vec3(x1, self.y, z1)
    
    def normalize(self):
        norme = sqrt(self.length2())
        if (norme != 0):
            return vec3(self.x/norme, self.y/norme, self.z/norme)
        else:
            return vec3(0,0,0)
    def length2(self):
        return self.x*self.x + self.y*self.y + self.z*self.z

class Triangle3D:
    def __init__(self, p1:vec3,p2:vec3,p3:vec3):
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3

    def projection(self, focal=1):
        return Triangle2D(self.p1.projection(focal), self.p2.projection(focal), self.p3.projection(focal))
    
    def translate(self, v:vec3):
        return Triangle3D(self.p1+v, self.p2+v, self.p3+v)

    def __str__(self) -> str:
        return f"p1:{self.p1}, p2:{self.p2}, p3:{self.p3}"
    
    def rotationX(self, pitch):
        return Triangle3D(self.p1.rotationX(pitch), self.p2.rotationX(pitch), self.p3.rotationX(pitch))
    def rotationY(self, yaw):
        return Triangle3D(self.p1.rotationY(yaw), self.p2.rotationY(yaw), self.p3.rotationY(yaw))
    





class Camera:
    def __init__(self, position:vec3, pitch, yaw, focalLength=1) -> None:
        self.position = position
        self.pitch = pitch
        self.yaw = yaw
        self.focalLength = focalLength

    def getLookAtDirection(self):
        return vec3(-sin(self.yaw)*cos(self.pitch), sin(self.pitch), cos(self.yaw)*cos(self.pitch))

    def getForwardDirection(self):
        return vec3(-sin(self.yaw), 0, cos(self.yaw))

    def getRightDirection(self):
        return vec3(cos(self.yaw), 0, sin(self.yaw))    


def produit_scalaire(v1:vec3, v2:vec3):
    return v1.x*v2.x + v1.y*v2.y + v1.z*v2.z

def LinePlaneIntersection(planeNormal, planePoint, v1:vec3, v2:vec3) -> vec3:
    u = v2-v1
    dotp = produit_scalaire(planeNormal, u)
    if (abs(dotp) < 1e-5):
        return vec3(0,0,0)
    w = (v1-planePoint)
    si = -produit_scalaire(planeNormal, w)/dotp
    u = si*u
    return v1 + u

def produit_vectoriel(v1:vec3, v2:vec3) -> vec3:
    x = v1.y*v2.z - v1.z*v2.y
    y = -(v1.x*v2.z - v1.z*v2.x)
    z = v1.x*v2.y - v1.y*v2.x
    return vec3(x,y,z)