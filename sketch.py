from p5 import *


def setup():
  global anglerotation
  angleMode(DEGREES)
  createCanvas(400, 400)
  anglerotation = 1
  background("black")
  global distancecircle
  distancecircle = 0
  global upordown
  upordown = 0.5
  

def draw():
  global anglerotation
  global distancecircle
  global upordown
  translate(200,200)
  rotate(anglerotation)
  anglerotation = anglerotation + (360/7)+0.5
  distancecircle = distancecircle + upordown

  if distancecircle > 200:
    upordown = -0.5

  if distancecircle < 0:
     upordown = 0.5

  
  strokeWeight(6)
  # R G B
  stroke(random(5,255),random(5,200), random(5,100)) # (0, 255)
  point(distancecircle, 0)
  
