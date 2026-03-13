import cv2 
import numpy as np
import imutils 
from datetime import datetime

'''
camara = cv2.VideoCapture("Preexamen.mp4")
fps=camara.get(cv2.CAP_PROP_FPS)
print(fps)
tiempo=int(10000/fps)

while (True):
    f,frame = camara.read()
    if f == False:
        break
    else:
        tiempo = datetime.now()
        frame = imutils.resize(frame, width=800, )
        cv2.namedWindow("Video",cv2.WINDOW_NORMAL)
        cv2.imshow("Video", frame)
        cv2.resizeWindow("Video",1200,700)
        key=cv2.waitKey(1)
        if key == ord('1'):
            nombre= "1"+".jpg" 
            cv2.imwrite(nombre,frame)
            print("imagen guardada")
        if key == ord('2'):
            nombre= "2"+".jpg" 
            cv2.imwrite(nombre,frame)
            print("imagen guardada")
        if key == ord('3'):
            nombre= "3"+".jpg" 
            cv2.imwrite(nombre,frame)
            print("imagen guardada")
        if key == ord('4'):
            nombre= "4"+".jpg" 
            cv2.imwrite(nombre,frame)
            print("imagen guardada")
        if key == ord('5'):
            nombre= "5"+".jpg" 
            cv2.imwrite(nombre,frame)
            print("imagen guardada")
    key=cv2.waitKey(1)
    if key == ord('a'):
        break
'''
'''
img2=cv2.imread("2.jpg")
img3=cv2.imread("3.jpg")
img4=cv2.imread("4.jpg")
img5=cv2.imread("5.jpg")
'''
'''
img1=cv2.imread("2.jpg")#para leer la imagen desde la carpeta de archivos 
_,valor=cv2.threshold(img1,20,20,cv2.THRESH_BINARY)#cada pixel que encuentre de un valor de 200 lo convierte a blanco y el que no a negro 
kernel=np.ones((6,6),np.uint8)
figura= cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
bordes=cv2.Canny(figura,3,3)
contornos,_=cv2.findContours(bordes,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(img1,contornos,-1,(0,255,0),2)

lista=[]
for i in range(len(contornos)):
    area = cv2.contourArea(contornos[i])
    if area > 9 and area < 308801:
        lista.append(area)
        print(f'Area:{area}')
        #cv2.drawContours(img1,contornos, i, (0,0,255),10)
        objeto= contornos[i]
        M=cv2.moments(objeto)
        if M['m00']!=0:
            cx=int(M['m10']/M['m00'])
            cy=int(M['m01']/M['m00'])
            img1=cv2.circle(img1, (cx,cy), radius=1,color=(0,0,255),thickness=1)
            cv2.drawContours(img1,contornos,i,(0,0,255),10)
            img1=cv2.putText(img1,"centro"+str(area),(cx,cy),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2,cv2.LINE_AA
                            )
cv2.putText(img1,"Num. DE OBJETOS ES :"+str(len(lista)),(200,25),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2,cv2.LINE_AA
                            )     


cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img1)
cv2.waitKey()
cv2.destroyAllWindows()
'''
'''
img1=cv2.imread("3.jpg")#para leer la imagen desde la carpeta de archivos 
_,valor=cv2.threshold(img1,50,50,cv2.THRESH_BINARY)#cada pixel que encuentre de un valor de 200 lo convierte a blanco y el que no a negro 
kernel=np.ones((6,6),np.uint8)
figura= cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
bordes=cv2.Canny(figura,3,3)
contornos,_=cv2.findContours(bordes,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(img1,contornos,-1,(0,255,0),2)

lista=[]
for i in range(len(contornos)):
    area = cv2.contourArea(contornos[i])
    if area > 9 and area < 308801:
        lista.append(area)
        print(f'Area:{area}')
        #cv2.drawContours(img1,contornos, i, (0,0,255),10)
        objeto= contornos[i]
        M=cv2.moments(objeto)
        if M['m00']!=0:
            cx=int(M['m10']/M['m00'])
            cy=int(M['m01']/M['m00'])
            img1=cv2.circle(img1, (cx,cy), radius=1,color=(0,0,255),thickness=1)
            cv2.drawContours(img1,contornos,i,(0,0,255),10)
            img1=cv2.putText(img1,"centro"+str(area),(cx,cy),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2,cv2.LINE_AA
                            )
cv2.putText(img1,"Num. DE OBJETOS ES :"+str(len(lista)),(200,25),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2,cv2.LINE_AA
                            )     


cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img1)
cv2.waitKey()
cv2.destroyAllWindows()
'''


import cv2
import numpy as np

img1 = cv2.imread("4.jpg")

# convertir a escala de grises
gris = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)

# desenfoque para eliminar ruido
blur = cv2.GaussianBlur(gris,(5,5),0)

# binarización
_,th = cv2.threshold(blur,120,255,cv2.THRESH_BINARY_INV)

# cerrar huecos
kernel = np.ones((7,7),np.uint8)
morf = cv2.morphologyEx(th,cv2.MORPH_CLOSE,kernel)

# detectar bordes
bordes = cv2.Canny(morf,50,150)

# encontrar contornos
contornos,_ = cv2.findContours(bordes,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)

lista = []

for i in range(len(contornos)):

    area = cv2.contourArea(contornos[i])

    if area > 3000:

        lista.append(area)

        objeto = contornos[i]

        M = cv2.moments(objeto)

        if M["m00"] != 0:

            cx = int(M["m10"]/M["m00"])
            cy = int(M["m01"]/M["m00"])

            cv2.circle(img1,(cx,cy),4,(0,0,255),-1)

            cv2.drawContours(img1,contornos,i,(0,255,0),3)

# mostrar numero de objetos
cv2.putText(img1,"Num. DE OBJETOS: "+str(len(lista)),(30,40),
            cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)
img1=cv2.putText(img1,"centro"+str(area),(cx,cy),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2,cv2.LINE_AA
                            )

cv2.imshow("Original",img1)
cv2.imshow("Threshold",th)
cv2.imshow("Bordes",bordes)

cv2.waitKey(0)
cv2.destroyAllWindows()