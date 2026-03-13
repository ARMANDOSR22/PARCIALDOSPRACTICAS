import cv2
import easygui as vent
import numpy as np 

def encontrarContorno(img):
    img=cv2.imread(img)
    img=cv2.resize(img,(600,600))
    img= cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    _,valor=cv2.threshold(img,240,255,cv2.THRESH_BINARY)#cada pixel que encuentre de un valor de 200 lo convierte a blanco y el que no a negro 
    kernel=np.ones((3,3),np.uint8)
    figura= cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
    contornos,_=cv2.findContours(figura,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    if len (contornos)==0:
        return None,img # vacio o nulo NONE 
    contornoprincipal= max(contornos,key=cv2.contourArea)
    return contornoprincipal, img 
    


imagen1 = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                           default="",filetypes=["*.jpg"])
contorno1, img1= encontrarContorno(imagen1)
#img1 = cv2.imread(imagen1)
imagen2 = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                           default="",filetypes=["*.jpg"])
contorno2,img2 = encontrarContorno(imagen2)
#img2 = cv2.imread(imagen2)

if contorno1 is None or contorno2 is None:
    print('alguna imagen no econtro el contorno')
else:
    similitud = cv2.matchShapes(contorno1,contorno2,cv2.CONTOURS_MATCH_I1,0)
    
if similitud < 0.01:
    print('los objetos son iguales')
else:
    print('los objetos no son iguales')



cv2.namedWindow("Imagen1",cv2.WINDOW_NORMAL)
cv2.imshow("Imagen1", img1)
cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img2)
cv2.waitKey()
cv2.destroyAllWindows()
'''import cv2
# Importa la librería OpenCV para procesamiento de imágenes

import easygui as vent
# Importa EasyGUI para abrir ventanas simples (seleccionar archivos)

import numpy as np 
# Importa numpy para crear matrices (usadas en kernels)

def encontrarContorno(img):
# Define una función llamada encontrarContorno
# Esta función recibe la ruta de una imagen y devuelve su contorno principal

    img = cv2.imread(img)
    # Lee la imagen desde la ruta recibida

    img = cv2.resize(img,(600,600))
    # Cambia el tamaño de la imagen a 600x600 píxeles

    img = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    # Convierte la imagen a escala de grises

    _,valor = cv2.threshold(img,240,255,cv2.THRESH_BINARY)
    # Convierte la imagen en blanco y negro
    # Los pixeles mayores a 240 se vuelven blancos
    # Los demás se vuelven negros

    kernel = np.ones((3,3),np.uint8)
    # Crea un kernel de 3x3 lleno de unos para operaciones morfológicas

    figura = cv2.morphologyEx(valor,cv2.MORPH_CLOSE,kernel)
    # Aplica la operación morfológica CLOSE
    # Esto sirve para cerrar huecos dentro de los objetos

    contornos,_ = cv2.findContours(figura,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
    # Busca todos los contornos presentes en la imagen binaria

    if len(contornos) == 0:
    # Si no se detecta ningún contorno

        return None, img
        # Regresa None (vacío) y la imagen procesada

    contornoprincipal = max(contornos, key=cv2.contourArea)
    # Busca el contorno con mayor área
    # Es decir, el objeto principal de la imagen

    return contornoprincipal, img
    # Devuelve el contorno principal y la imagen procesada


# ----------------------------------------------------

imagen1 = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                           default="",filetypes=["*.jpg"])
# Abre una ventana para seleccionar la primera imagen

contorno1, img1 = encontrarContorno(imagen1)
# Llama a la función encontrarContorno para obtener el contorno principal de la imagen 1


imagen2 = vent.fileopenbox(msg="Abrir Imagen", title="Abrir",
                           default="",filetypes=["*.jpg"])
# Abre una ventana para seleccionar la segunda imagen

contorno2, img2 = encontrarContorno(imagen2)
# Obtiene el contorno principal de la imagen 2


# ----------------------------------------------------

if contorno1 is None or contorno2 is None:
# Verifica si alguna imagen no tiene contornos detectados

    print('alguna imagen no econtro el contorno')
    # Muestra un mensaje indicando que no se detectó el objeto

else:
    similitud = cv2.matchShapes(contorno1,contorno2,
                                cv2.CONTOURS_MATCH_I1,0)
    # Compara las formas de los dos contornos
    # matchShapes calcula qué tan similares son las formas


# ----------------------------------------------------

if similitud < 0.01:
# Si el valor de similitud es muy pequeño

    print('los objetos son iguales')
    # Significa que los objetos tienen formas muy parecidas

else:
    print('los objetos no son iguales')
    # Si el valor es mayor, las formas son diferentes


# ----------------------------------------------------

cv2.namedWindow("Imagen1",cv2.WINDOW_NORMAL)
# Crea una ventana redimensionable para la primera imagen

cv2.imshow("Imagen1", img1)
# Muestra la primera imagen

cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
# Crea una ventana para la segunda imagen

cv2.imshow("Ventana", img2)
# Muestra la segunda imagen

cv2.waitKey()
# Espera a que el usuario presione una tecla

cv2.destroyAllWindows()
# Cierra todas las ventanas de OpenCV'''