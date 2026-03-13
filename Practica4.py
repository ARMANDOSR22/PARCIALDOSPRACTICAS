import cv2
import easygui as vent
import numpy as np
imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                           default="",filetypes=["*.jpeg"])
img = cv2.imread(imagen)
img=cv2.resize(img,(600,600))
copia = img.copy()
copia= cv2.cvtColor(copia,cv2.COLOR_BGR2GRAY)
imgmedian=cv2.medianBlur(copia,5)
_,valor=cv2.threshold(copia,240,255,cv2.THRESH_BINARY)#cada pixel que encuentre de un valor de 200 lo convierte a blanco y el que no a negro 
kernel=np.ones((3,3),np.uint8)
figura= cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
contornos,_=cv2.findContours(figura,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)

print(len(contornos))
lista=[]
for i in range(len(contornos)):
    area = cv2.contourArea(contornos[i])
    if area > 1000 and area < 308801:
        lista.append(area)
        print(f'Area:{area}')
        cv2.drawContours(img,contornos, i, (0,0,255),10)
        objeto= contornos[i]
        M=cv2.moments(objeto)
        if M['m00']!=0:
            cx=int(M['m10']/M['m00'])
            cy=int(M['m01']/M['m00'])
            img=cv2.circle(img, (cx,cy), radius=1,color=(0,255,0),thickness=1)
            cv2.drawContours(img,contornos,i,(0,0,255),10)
            img=cv2.putText(img,"centro"+str(area),(cx,cy),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2,cv2.LINE_AA
                            )
cv2.putText(img,"Num. DE OBJETOS ES :"+str(len(lista)),(25,25),
                            cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2,cv2.LINE_AA
                            )     
cv2.namedWindow("copia",cv2.WINDOW_NORMAL)
cv2.imshow("copia", figura)
cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img)
cv2.waitKey()
cv2.destroyAllWindows()
'''import cv2
# Importa la librería OpenCV para trabajar con imágenes

import easygui as vent
# Importa EasyGUI para mostrar ventanas de selección de archivos

import numpy as np
# Importa numpy para crear matrices (usadas en kernels morfológicos)

imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                           default="",filetypes=["*.jpeg"])
# Abre una ventana para seleccionar una imagen con extensión .jpeg

img = cv2.imread(imagen)
# Lee la imagen seleccionada

img = cv2.resize(img,(600,600))
# Cambia el tamaño de la imagen a 600x600 píxeles

copia = img.copy()
# Crea una copia de la imagen original para procesarla

copia = cv2.cvtColor(copia,cv2.COLOR_BGR2GRAY)
# Convierte la imagen a escala de grises para facilitar el procesamiento

imgmedian = cv2.medianBlur(copia,5)
# Aplica un filtro de mediana a la imagen en gris
# Este filtro elimina ruido tipo "sal y pimienta"

_,valor = cv2.threshold(copia,240,255,cv2.THRESH_BINARY)
# Convierte la imagen en blanco y negro
# Los pixeles mayores a 240 se vuelven blancos
# Los menores se vuelven negros

kernel = np.ones((3,3),np.uint8)
# Crea un kernel de 3x3 lleno de unos para operaciones morfológicas

figura = cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
# Aplica la operación morfológica CLOSE
# Sirve para cerrar pequeños huecos dentro de los objetos

contornos,_ = cv2.findContours(figura,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
# Busca los contornos de los objetos en la imagen binaria
# RETR_TREE recupera todos los contornos y su jerarquía

print(len(contornos))
# Imprime en consola el número total de contornos detectados

lista = []
# Lista para guardar las áreas de los objetos válidos

for i in range(len(contornos)):
# Recorre todos los contornos detectados

    area = cv2.contourArea(contornos[i])
    # Calcula el área del contorno actual

    if area > 1000 and area < 308801:
    # Filtra los contornos por tamaño
    # Ignora objetos muy pequeños o demasiado grandes

        lista.append(area)
        # Guarda el área en la lista

        print(f'Area:{area}')
        # Imprime el área del objeto en consola

        cv2.drawContours(img,contornos, i, (0,0,255),10)
        # Dibuja el contorno del objeto en rojo

        objeto = contornos[i]
        # Guarda el contorno actual

        M = cv2.moments(objeto)
        # Calcula los momentos del contorno para encontrar el centro

        if M['m00'] != 0:
        # Evita división entre cero

            cx = int(M['m10']/M['m00'])
            # Calcula la coordenada X del centro del objeto

            cy = int(M['m01']/M['m00'])
            # Calcula la coordenada Y del centro del objeto

            img = cv2.circle(img, (cx,cy), radius=1,
                             color=(0,255,0),thickness=1)
            # Dibuja un punto verde en el centro del objeto

            cv2.drawContours(img,contornos,i,(0,0,255),10)
            # Vuelve a dibujar el contorno del objeto

            img = cv2.putText(img,"centro"+str(area),(cx,cy),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,(0,255,0),2,cv2.LINE_AA)
            # Escribe texto cerca del centro indicando el área

cv2.putText(img,"Num. DE OBJETOS ES :"+str(len(lista)),(25,25),
            cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2,cv2.LINE_AA)
# Escribe en la imagen el número total de objetos detectados

cv2.namedWindow("copia",cv2.WINDOW_NORMAL)
# Crea una ventana redimensionable

cv2.imshow("copia", figura)
# Muestra la imagen binaria procesada

cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
# Crea otra ventana

cv2.imshow("Ventana", img)
# Muestra la imagen original con contornos y centros

cv2.waitKey()
# Espera que el usuario presione una tecla

cv2.destroyAllWindows()
# Cierra todas las ventanas abiertas'''