import cv2 
import easygui as vent
import numpy as np
import pyttsx3

###########################################################################################################

voz = pyttsx3.init()
voces = voz.getProperty('voices')
velocidad = voz.setProperty('rate', 150)
volumen = voz.setProperty('volume', 1)
voz.setProperty('voice', voces[0].id)
hablar = input("Escribe la palabra o frace decir \n")
voz.say(hablar)
voz.runAndWait()


############################################################################################################
def extraerCaracteristicas(imagen):
    img = cv2.imread(imagen)
    img = cv2.resize(img, (600, 600))
    copia = img.copy()
    copia = cv2.cvtColor(copia, cv2.COLOR_BGR2GRAY)
    sift = cv2.SIFT_create(nfeatures=150)
    pr, d = sift.detectAndCompute(copia, None)
    return img, pr, d
    
def compararimgenes(pr,d,pr2,d2):
    bf = cv2.BFMatcher()
    concidencias = bf.knnMatch(d, d2, k=2)
    caracteristicas = []
    for a in concidencias:
        if len(a) == 2:
            c, b = a
            if c.distance < 0.6 * b.distance:
                caracteristicas.append(c)

    if max(len(pr), len(pr2)) > 0:
        similitud = len(caracteristicas) / min(len(pr), len(pr2))
    else:
        similitud = 0
        
    return similitud, caracteristicas
                
############################################################################################################

imagen1 = vent.fileopenbox(msg='Abrir imagen', title='Abrir imagen', default='', filetypes=['*.png'])
img, pr, d = extraerCaracteristicas(imagen1)


 
imagen2 = vent.fileopenbox(msg='Abrir imagen', title='Abrir imagen', default='', filetypes=['*.png'])
img2, pr2, d2 = extraerCaracteristicas(imagen2)

#############################################################################################################

if img is None or img2 is None:
    print("Error al Cargar")
else:
    similitud,caracteristicas = compararimgenes(pr,d,pr2,d2)
    print("Puntos de referencia de la imagen 1", len(pr))
    print("Puntos de referencia de la imagen 2", len(pr2))
    print("Caracteristicas encontradas", len(caracteristicas))
    print("Similitud", similitud)
    voz.say("los objetos tienen")
    sim= round(similitud,2)
    voz.say(sim)
    voz.say(" % de similitud")
    

    resultado = cv2.drawMatches(img, pr, img2, pr2, caracteristicas, None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    
    if similitud > 0.5 and len(caracteristicas) > 30:
        print("es la misma imagen")
        voz.say("es la misma imagen")
        voz.runAndWait()
    else:
        print("no es la misma imagen")
        voz.say("no es la misma imagen")
        
#############################################################################################################
'''
def escribir_texto(imagen, texto, y):
    cv2.putText(imagen, texto, (10, y),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

texto_resultado = "Iguales" if similitud == 1.0 else "Diferentes"

escribir_texto(img, "C: " + str(len(caracteristicas)), 40)
escribir_texto(img, "PR: " + str(len(pr)), 80)
escribir_texto(img, "S: " + str(round(similitud, 2)), 120)
escribir_texto(img, "M: " + texto_resultado, 160)

escribir_texto(img2, "C: " + str(len(caracteristicas)), 40)
escribir_texto(img2, "PR: " + str(len(pr2)), 80)
escribir_texto(img2, "S: " + str(round(similitud, 2)), 120)
escribir_texto(img2, "M: " + texto_resultado, 160)
'''
#########

voz.runAndWait()
        
cv2.namedWindow('Imagen1', cv2.WINDOW_NORMAL)
cv2.imshow('Imagen1', img)

cv2.namedWindow('Imagen2', cv2.WINDOW_NORMAL)
cv2.imshow('Imagen2', img2)

cv2.namedWindow('Resultado', cv2.WINDOW_NORMAL)
cv2.imshow('Resultado', resultado)

cv2.waitKey(0)
cv2.destroyAllWindows()
'''import cv2 
# Importa la librería OpenCV para procesamiento de imágenes y visión artificial

import easygui as vent
# Importa easygui para mostrar ventanas gráficas simples (como abrir archivos)

import numpy as np
# Importa numpy para operaciones matemáticas y manejo de matrices

import pyttsx3
# Importa la librería para convertir texto en voz

###########################################################################################################

voz = pyttsx3.init()
# Inicializa el motor de voz

voces = voz.getProperty('voices')
# Obtiene la lista de voces disponibles en el sistema

velocidad = voz.setProperty('rate', 150)
# Configura la velocidad con la que hablará la voz

volumen = voz.setProperty('volume', 1)
# Configura el volumen de la voz (1 es el máximo)

voz.setProperty('voice', voces[0].id)
# Selecciona la primera voz disponible del sistema

hablar = input("Escribe la palabra o frace decir \n")
# Pide al usuario que escriba una frase en la consola

voz.say(hablar)
# El motor de voz prepara la frase para decirla

voz.runAndWait()
# Ejecuta el motor de voz y pronuncia la frase

############################################################################################################

def extraerCaracteristicas(imagen):
# Función para extraer características importantes de una imagen

    img = cv2.imread(imagen)
    # Carga la imagen desde la ruta seleccionada

    img = cv2.resize(img, (600, 600))
    # Cambia el tamaño de la imagen a 600x600 píxeles

    copia = img.copy()
    # Crea una copia de la imagen original

    copia = cv2.cvtColor(copia, cv2.COLOR_BGR2GRAY)
    # Convierte la imagen a escala de grises

    sift = cv2.SIFT_create(nfeatures=150)
    # Crea el detector SIFT para encontrar puntos clave en la imagen

    pr, d = sift.detectAndCompute(copia, None)
    # Detecta puntos clave (pr) y descriptores (d) de la imagen

    return img, pr, d
    # Regresa la imagen original, puntos clave y descriptores
    
def compararimgenes(pr,d,pr2,d2):
# Función para comparar las características de dos imágenes

    bf = cv2.BFMatcher()
    # Crea un comparador de descriptores (Brute Force Matcher)

    concidencias = bf.knnMatch(d, d2, k=2)
    # Busca las 2 coincidencias más cercanas entre los descriptores

    caracteristicas = []
    # Lista para guardar las coincidencias válidas

    for a in concidencias:
    # Recorre todas las coincidencias encontradas

        if len(a) == 2:
        # Verifica que existan dos coincidencias para aplicar el filtro

            c, b = a
            # Guarda las dos coincidencias más cercanas

            if c.distance < 0.6 * b.distance:
            # Aplica el filtro de Lowe para eliminar coincidencias incorrectas

                caracteristicas.append(c)
                # Guarda la coincidencia válida

    if max(len(pr), len(pr2)) > 0:
    # Verifica que haya puntos clave en ambas imágenes

        similitud = len(caracteristicas) / min(len(pr), len(pr2))
        # Calcula el porcentaje de similitud entre imágenes

    else:
        similitud = 0
        # Si no hay puntos clave, la similitud es 0
        
    return similitud, caracteristicas
    # Regresa el valor de similitud y las coincidencias encontradas
                
############################################################################################################

imagen1 = vent.fileopenbox(msg='Abrir imagen', title='Abrir imagen', default='', filetypes=['*.png'])
# Abre una ventana para seleccionar la primera imagen

img, pr, d = extraerCaracteristicas(imagen1)
# Extrae las características de la primera imagen

imagen2 = vent.fileopenbox(msg='Abrir imagen', title='Abrir imagen', default='', filetypes=['*.png'])
# Abre una ventana para seleccionar la segunda imagen

img2, pr2, d2 = extraerCaracteristicas(imagen2)
# Extrae las características de la segunda imagen

#############################################################################################################

if img is None or img2 is None:
# Verifica si alguna imagen no se cargó correctamente

    print("Error al Cargar")
    # Muestra mensaje de error

else:
    similitud,caracteristicas = compararimgenes(pr,d,pr2,d2)
    # Compara las dos imágenes usando sus características

    print("Puntos de referencia de la imagen 1", len(pr))
    # Muestra cuantos puntos clave tiene la imagen 1

    print("Puntos de referencia de la imagen 2", len(pr2))
    # Muestra cuantos puntos clave tiene la imagen 2

    print("Caracteristicas encontradas", len(caracteristicas))
    # Muestra el número de coincidencias entre las imágenes

    print("Similitud", similitud)
    # Muestra el valor de similitud calculado

    voz.say("los objetos tienen")
    # La computadora dice esta frase

    sim= round(similitud,2)
    # Redondea el valor de similitud a 2 decimales

    voz.say(sim)
    # La computadora dice el valor de la similitud

    voz.say(" % de similitud")
    # La computadora dice el porcentaje de similitud
    

    resultado = cv2.drawMatches(img, pr, img2, pr2, caracteristicas, None, flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    # Dibuja líneas entre los puntos coincidentes de ambas imágenes
    
    if similitud > 0.5 and len(caracteristicas) > 30:
    # Si la similitud es mayor a 50% y hay más de 30 coincidencias

        print("es la misma imagen")
        # Muestra que son iguales

        voz.say("es la misma imagen")
        # La computadora lo dice en voz

        voz.runAndWait()
        # Ejecuta la voz

    else:
        print("no es la misma imagen")
        # Muestra que las imágenes son diferentes

        voz.say("no es la misma imagen")
        # La computadora lo dice en voz
        
#############################################################################################################

voz.runAndWait()
# Ejecuta cualquier frase pendiente del motor de voz
        
cv2.namedWindow('Imagen1', cv2.WINDOW_NORMAL)
# Crea una ventana ajustable para mostrar la imagen 1

cv2.imshow('Imagen1', img)
# Muestra la primera imagen

cv2.namedWindow('Imagen2', cv2.WINDOW_NORMAL)
# Crea una ventana para la segunda imagen

cv2.imshow('Imagen2', img2)
# Muestra la segunda imagen

cv2.namedWindow('Resultado', cv2.WINDOW_NORMAL)
# Crea una ventana para mostrar coincidencias

cv2.imshow('Resultado', resultado)
# Muestra las coincidencias entre ambas imágenes

cv2.waitKey(0)
# Espera hasta que el usuario presione una tecla

cv2.destroyAllWindows()
# Cierra todas las ventanas abiertas'''
