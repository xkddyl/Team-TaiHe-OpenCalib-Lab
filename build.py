"""Deterministic teaching resources. No source assets or random inputs."""
import math
from pathlib import Path

def header(name):
    return f'''#usda 1.0
(
    defaultPrim = "{name}"
    metersPerUnit = 1
    upAxis = "Z"
)
def Xform "{name}"
{{
'''

def transform(position,angle=0,scale=(1,1,1)):
    return f'''    double3 xformOp:translate = {position}
    double xformOp:rotateZ = {angle}
    double3 xformOp:scale = {scale}
    uniform token[] xformOpOrder = ["xformOp:translate", "xformOp:rotateZ", "xformOp:scale"]
'''

def cube(name,pos,size,color):
    return f'''def Cube "{name}"
{{
    double size = 1
    color3f[] primvars:displayColor = [{color}]
{transform(pos,scale=size)}}}
'''

def board():
    s=header('Grid')+cube('Frame',(0,.01,0),(.49,.018,.34),(.14,.19,.25))
    for i in range(6):
        for j in range(9):
            shade=.012 if (i+j)%2==0 else .95
            s+=cube(f'Cell_{i}_{j}',(round((j-4)*.05,3),0,round((2.5-i)*.05,3)),(.05,.002,.05),(shade,)*3)
    return s+'}\n'

def room():
    s=header('World')
    for name,pos,size in [('Floor',(0,0,-.05),(6,5,.1)),('Ceiling',(0,0,3.05),(6,5,.1)),
                          ('North',(0,2.55,1.5),(6,.1,3)),('South',(0,-2.55,1.5),(6,.1,3)),
                          ('East',(3.05,0,1.5),(.1,5,3)),('West',(-3.05,0,1.5),(.1,5,3))]:
        s+=cube(name,pos,size,(.22,.29,.36) if name=='Floor' else (.76,.81,.84))
    for i,x in enumerate((-1.8,-.6,.6,1.8)):
        for j,(pos,a) in enumerate([((x,2.46,1.45),0),((-2.96,x,1.45),90),((2.96,x,1.45),-90)]):
            s+=f'''def Xform "Board_{4*j+i+1:02}" (
    prepend references = @./assets/Grid.usda@</Grid>
)
{{
{transform(pos,a)}}}
'''
        s+=f'''def RectLight "Softbox_{i}"
{{
    float inputs:intensity = 550
    float inputs:width = 1
    float inputs:height = 1
{transform((x,0,2.94))}}}
'''
    for name,pos,tilt in [('Overview',(0,-2.25,1.6),88),('Top',(0,0,2.85),0),('Detail',(-.6,1.65,1.45),90)]:
        s+=f'''def Camera "{name}"
{{
    float focalLength = {32 if name=='Detail' else 14}
    float horizontalAperture = 36
    float verticalAperture = 24
    float2 clippingRange = (0.01, 50)
    double3 xformOp:translate = {pos}
    double xformOp:rotateX = {tilt}
    uniform token[] xformOpOrder = ["xformOp:translate", "xformOp:rotateX"]
}}
'''
    return s+'}\n'

def resources():
    csv='x_m,y_m,z_m,u_px,v_px\n'
    for i in range(5):
        for j in range(8):
            x=(j-3.5)*.05
            y=(i-2)*.05
            csv+=f'{x:.3f},{y:.3f},1,{320+600*x+.2*(-1)**i:.2f},{240+600*y+.1*(-1)**j:.2f}\n'
    return {'Calibration_Room_Preview.usda':room(),'assets/Grid.usda':board(),'data/corners.csv':csv}

if __name__=='__main__':
    for name,body in resources().items():
        path=Path(__file__).resolve().parent/name
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(body.encode())
