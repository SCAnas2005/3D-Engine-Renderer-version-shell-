
from settings import *
from lib_math import *

pixelBuffer = ["*"]*(width*height)

    
class LightSource:
    def __init__(self, position:vec3):
        self.position = position

def draw():
    print("".join(pixelBuffer), end="")

def clear(char):
    for i in range(width*height):
        pixelBuffer[i] = char
            

def putPixel(v:vec2, pixel):
    px = round(v.x)
    py = round(v.y)
    if (0 <= px < width and 0 <= py < height):
        pixelBuffer[py*width+px] = pixel

def putTriangle(tri:Triangle2D, char):
    def eq(p, a, b):
        ab = {"x":b.x-a.x, "y":b.y-a.y}
        ap = {"x":p.x-a.x, "y":p.y-a.y}
        return (ab["x"]*ap["y"]-ab["y"]*ap["x"])
        # return (a.x-p.x)*(b.y-p.y)-(a.y-p.y)*(b.x-p.x)
    
    def on_segment(p, a, b):
        return abs(eq(p, a, b)) <= 10 and min(a.x, b.x) <= p.x <= max(a.x, b.x) and min(a.y, b.y) <= p.y <= max(a.y, b.y)

    xmin = round(min(tri.p1.x, tri.p2.x, tri.p3.x))
    xmax = round(max(tri.p1.x, tri.p2.x, tri.p3.x))+1
    ymin = round(min(tri.p1.y, tri.p2.y, tri.p3.y))
    ymax = round(max(tri.p1.y, tri.p2.y, tri.p3.y))+1
    for y in range(ymin, ymax):
        if 0 <= y < height:
            for x in range(xmin, xmax):
                if 0 <= x < width:
                    pos = vec2(x, y)
                    w1 = eq(pos, tri.p3, tri.p1)
                    w2 = eq(pos, tri.p1, tri.p2)
                    w3 = eq(pos, tri.p2, tri.p3)
                    if (w1 >= 0 and w2 >= 0 and w3 >= 0) or (-w1 >= 0 and -w2 >= 0 and -w3 >= 0):
                        putPixel(pos, char)


    
def loadObj(filePath):
    file = open(filePath)
    lines = [line.rstrip("\n").split(" ") for line in file.readlines() if line.rstrip("\n")]
    vertices = []
    faces = []
    for line in lines:
        if line[0] == "v":
            vertex = list(map(float, line[1:]))
            vertices.append(vec3(vertex[0], vertex[1], vertex[2]))
        elif line[0] == "f":
            faces.append(list(map(int, line[1:]))) 
        
    triangles = []
    for face in faces:
        if len(face) == 3:
            t = Triangle3D(vertices[face[0]-1], vertices[face[1]-1], vertices[face[2]-1])
            triangles.append(t)
        # elif len(face) == 4:
        #     t1 = Triangle3D(vertices[face[0]-1], vertices[face[1]-1], vertices[face[2]-1])
        #     t2 = Triangle3D(vertices[face[2]-1], vertices[face[3]-1], vertices[face[0]-1])
        #     triangles.append(t1)
        #     triangles.append(t2)
        elif len(face) > 3:
            v0 = vertices[face[0]-1]
            for i in range(1, len(face)-1):
                vi1 = vertices[face[i]-1]
                vi2 = vertices[face[i+1]-1]
                t = Triangle3D(v0, vi1, vi2)
                triangles.append(t)
    file.close()
    return triangles


def clip(triangle, camPos, planeNormal):
    def inZ(planeNormal, planePoint, tri:Triangle3D):
        in_ = []
        out = []
        vert1 = produit_scalaire(planePoint-tri.p1, planeNormal)
        vert2 = produit_scalaire(planePoint-tri.p2, planeNormal)
        vert3 = produit_scalaire(planePoint-tri.p3, planeNormal)

        out.append(tri.p1) if vert1 > 0 else in_.append(tri.p1)
        out.append(tri.p2) if vert2 > 0 else in_.append(tri.p2)
        out.append(tri.p3) if vert3 > 0 else in_.append(tri.p3)

        return out, in_, vert1+vert3>0

        
    zNear = camPos + 0.1*planeNormal
    out, in_, is_inverted = inZ(planeNormal, zNear, triangle)

    if (len(out) == 0):
        return [triangle]
    elif (len(out) == 3):
        return []
    elif (len(out) == 1):
        intersection0 = LinePlaneIntersection(planeNormal, zNear, out[0], in_[0])
        intersection1 = LinePlaneIntersection(planeNormal, zNear, out[0], in_[1])
        if (is_inverted):
            return [
                Triangle3D(intersection0, in_[1], intersection0),
                Triangle3D(intersection1, in_[1], in_[0])
            ]
        else:
            return [
                Triangle3D(intersection0, in_[0], intersection1),
                Triangle3D(intersection1, in_[0], in_[1])
            ]
    else: #(len(out) == 2):
        intersection0 = LinePlaneIntersection(planeNormal, zNear, out[0], in_[0])
        intersection1 = LinePlaneIntersection(planeNormal, zNear, out[1], in_[0])
        if is_inverted:
            return [Triangle3D(intersection0, in_[0], intersection1)]
        else:
            return [
                Triangle3D(intersection0, intersection1, in_[0])
            ]


lightGradient = ".,;la#@"

def diffuseLight(planeNormal:vec3, light:LightSource, v) -> str:
    lightVector = light.position-v
    intensity = produit_scalaire(lightVector.normalize(), planeNormal.normalize())
    l = round(intensity * (len(lightGradient)-1) )
    return lightGradient[l] if intensity >= 0 else lightGradient[0]


def putMesh(list:list[Triangle3D], cam:Camera, light:LightSource):
    def distanceTriangle(tri:Triangle3D):
        distanceVector = (tri.p1+tri.p2+tri.p3)/3 - cam.position
        return distanceVector.length2()

    list.sort(key=distanceTriangle, reverse=True)

    lookAt = cam.getLookAtDirection()
    for triangle in list:
        clippedTriangles = clip(triangle, cam.position, lookAt)
        for clippedTri in clippedTriangles:
            tri_normal_plane_vec = produit_vectoriel(clippedTri.p2-clippedTri.p1, clippedTri.p3-clippedTri.p1)
            if (produit_scalaire(tri_normal_plane_vec, clippedTri.p1 - cam.position) < 0):
                lStr = diffuseLight(tri_normal_plane_vec, light, clippedTri.p1)
                putTriangle(clippedTri.translate(-1*cam.position).rotationY(cam.yaw).rotationX(cam.pitch).projection(cam.focalLength).toScreen(), lStr)
                
            

