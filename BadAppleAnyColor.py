#imports
import imageio.v3 as iio
import cv2
from PIL import Image
import random

#inputs/needed stuff to make it so you don't put all the values in then it crashes
FileLocation = input("Enter the location for the bad apple music video! ")

cap = cv2.VideoCapture(FileLocation)

if not cap.isOpened(): 
 print("could not open :",FileLocation)

FileName = input("Enter the file name you would like to use for the final video (Don't include a file type) ")

bb = int(input("Type in the blue value to replace black with "))
bg = int(input("Type in the green value to replace black with "))
br = int(input("Type in the red value to replace black with "))

wb = int(input("Type in the blue value to replace white with "))
wg = int(input("Type in the green value to replace white with "))
wr = int(input("Type in the red value to replace white with "))

blacks = (bb,bg,br)
whites = (wb,wg,wr)

waittime = 30
#setup stuff
print("Please wait this may take a while...")
ScaleW = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
ScaleH = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = cap.get(cv2.CAP_PROP_FPS)

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(FileName + '.mp4',fourcc, fps, (ScaleW,ScaleH))

frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

X = 0
Y = 0




cycle = waittime
#looping the roo- loop that edits the video
for i in range(frames):
 
 ret, frame = cap.read()
 if not ret: break
 X = 0
 Y = 0
 if cycle == waittime:
  cycle = 0
  
 else:
  cycle += 1
 for i in range(ScaleH * ScaleW):
  
  if frame[Y,X,0] < 128:
   frame[Y, X] = blacks
  else:
   frame[Y, X] = whites

  if X == ScaleW -1:
    X = 0
    Y += 1
  else:
     X += 1

 
  
 if cycle == 30:
  print("Processing...")
 out.write(frame)


cap.release()
out.release()
print("finished")