import os
import cv2
from PIL import Image

os.chdir("/Users/joshdi/Documents/Jetlearn/OpenCV/Lesson6/photos")

path="/Users/joshdi/Documents/Jetlearn/OpenCV/Lesson6/photos"

meanWidth=0
meanHeight=0

num_of_images=len(os.listdir('.'))
print(num_of_images)


for file in os.listdir('.'):
    img=Image.open(os.path.join(path,file))
    width,height=img.size
    meanWidth=meanWidth+width
    meanHeight=meanHeight+height
meanWidth=meanWidth//num_of_images
meanHeight=meanHeight//num_of_images
print("Mean Width: ",meanWidth)
print("Mean Height",meanHeight)

for file in os.listdir('.'):
    img=Image.open(os.path.join(path,file))
    resizedImg=img.resize((meanWidth,meanHeight))
    resizedImg.save(file,'JPEG',quality=100)
    print("Image is Resized")



def vidGenerator():
    videoname="MyVideo.avi"
    os.chdir("/Users/joshdi/Documents/Jetlearn/OpenCV/Lesson6/photos")
    images=[]

    for img in os.listdir('.'):
        images.append(img)
        print("Hi")
    
    frame=cv2.imread(os.path.join(".",images[0]))
    height,width,layer=frame.shape
    video=cv2.VideoWriter(videoname,0,1,(width,height))
    print("Hello")

    for image in images:
        video.write(cv2.imread(os.path.join(".",image)))
    print("Welcome")
    cv2.destroyAllWindows()
    video.release()

vidGenerator()