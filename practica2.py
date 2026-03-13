import cv2
import easygui as vent
import numpy as np
imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrie",
                           default="",filetypes=["*.jpg"])
img = cv2.imread(imagen)
copia=img.copy()
copia=cv2.cvtColor(copia,cv2.COLOR_BGR2GRAY)
copia= cv2.GaussianBlur(copia,(9,9),0)
_,valor=cv2.threshold(copia,250,255,cv2.THRESH_BINARY)#cada pixel que encuentre de un valor de 200 lo convierte a blanco y el que no a negro 
kernel=np.ones((9,9),np.uint8)
figura= cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
bordes=cv2.Canny(figura,9,9)
contornos,_=cv2.findContours(bordes,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
cv2.drawContours(img,contornos,-1,(0,255,0),2)
lista= []
for i in range(len(contornos)):
    area = cv2.contourArea(contornos[i])
    print(area)
    if area> 1300:
        print(area)
        cv2.drawContours(img,contornos[i],
                         -1, (0,255,0),5)
        lista.append(area)

print(f"los objetos son{len(lista)}")    
cv2.namedWindow("canny",cv2.WINDOW_NORMAL)
cv2.imshow("canny", bordes)
cv2.namedWindow("VentanaGris",cv2.WINDOW_NORMAL)
cv2.imshow("VentanaGris", copia)
cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img)
cv2.waitKey()
cv2.destroyAllWindows()
'''import cv2
# Importa la librería OpenCV para procesamiento de imágenes

import easygui as vent
# Importa EasyGUI para abrir ventanas simples (por ejemplo seleccionar archivos)

import numpy as np
# Importa numpy para trabajar con matrices y crear kernels

imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrie",
                           default="",filetypes=["*.jpg"])
# Abre una ventana para seleccionar una imagen .jpg desde la computadora

img = cv2.imread(imagen)
# Lee la imagen seleccionada

copia = img.copy()
# Hace una copia de la imagen original para no modificar la original durante el procesamiento

copia = cv2.cvtColor(copia,cv2.COLOR_BGR2GRAY)
# Convierte la imagen a escala de grises para facilitar el procesamiento

copia = cv2.GaussianBlur(copia,(9,9),0)
# Aplica un filtro gaussiano para suavizar la imagen y eliminar ruido
# (9,9) es el tamaño del kernel

_,valor = cv2.threshold(copia,250,255,cv2.THRESH_BINARY)
# Convierte la imagen a blanco y negro
# Los pixeles mayores a 250 se vuelven blancos (255)
# Los menores se vuelven negros

kernel = np.ones((9,9),np.uint8)
# Crea una matriz de 9x9 llena de unos
# Se usa para operaciones morfológicas

figura = cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
# Aplica la operación morfológica CLOSE
# Esto sirve para cerrar huecos dentro de los objetos

bordes = cv2.Canny(figura,9,9)
# Detecta los bordes de los objetos usando el detector de Canny

contornos,_ = cv2.findContours(bordes,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
# Encuentra los contornos de los objetos detectados
# RETR_EXTERNAL solo busca contornos externos
# CHAIN_APPROX_SIMPLE reduce la cantidad de puntos del contorno

cv2.drawContours(img,contornos,-1,(0,255,0),2)
# Dibuja todos los contornos detectados sobre la imagen original
# -1 significa que dibuja todos los contornos

lista = []
# Crea una lista vacía para guardar las áreas de los objetos detectados

for i in range(len(contornos)):
# Recorre todos los contornos encontrados

    area = cv2.contourArea(contornos[i])
    # Calcula el área del contorno actual

    print(area)
    # Imprime el área del contorno en la consola

    if area > 1300:
    # Filtra objetos pequeños (ruido)
    # Solo considera objetos con área mayor a 1300 pixeles

        print(area)
        # Vuelve a imprimir el área válida

        cv2.drawContours(img,contornos[i],
                         -1,(0,255,0),5)
        # Dibuja el contorno del objeto válido con línea más gruesa

        lista.append(area)
        # Guarda el área en la lista

print(f"los objetos son{len(lista)}")
# Imprime cuántos objetos fueron detectados
# len(lista) es el número de objetos

cv2.namedWindow("canny",cv2.WINDOW_NORMAL)
# Crea una ventana redimensionable llamada "canny"

cv2.imshow("canny", bordes)
# Muestra la imagen de bordes detectados

cv2.namedWindow("VentanaGris",cv2.WINDOW_NORMAL)
# Crea una ventana para la imagen procesada en gris

cv2.imshow("VentanaGris", copia)
# Muestra la imagen en escala de grises después del blur

cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
# Crea una ventana para la imagen original

cv2.imshow("Ventana", img)
# Muestra la imagen original con los contornos dibujados

cv2.waitKey()
# Espera a que el usuario presione una tecla

cv2.destroyAllWindows()
# Cierra todas las ventanas abiertas'''