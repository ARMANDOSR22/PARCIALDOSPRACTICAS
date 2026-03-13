import cv2
import easygui as vent


def extraercaractersiticas(imagen):
    img=cv2.imread(imagen)
    img=cv2.resize(img,(600,600))
    copia=img.copy()
    copia=cv2.cvtColor(copia,cv2.COLOR_BGR2GRAY)
    sift=cv2.SIFT_create(nfeatures=150)
    pr,d= sift.detectAndCompute(copia,None)
    
    return img,pr,d
def compararImagenes(pr,d,pr2,d2):
    bf=cv2.BFMatcher()
    coinsidencias= bf.knnMatch(d,d2,k=2)
    caracteristicas=[]
    for a in coinsidencias:
        if len (a)==2:
            c,b = a
            if c.distance <0.6* b.distance:
                caracteristicas.append(c) 
    if max(len(pr),len(pr2))>0:
        similitud=len(caracteristicas)/min(len(pr),len(pr2))
    else:
        similitud=0
    return similitud, caracteristicas
    

    
imagen1 = vent.fileopenbox(msg="Abrir Imagen", title="Abrie",
                           default="",filetypes=["*.jpg"])

img,pr,d=extraercaractersiticas(imagen1)
#img1 = cv2.imread(imagen1)

imagen2 = vent.fileopenbox(msg="Abrir Imagen", title="Abrie",
                           default="",filetypes=["*.jpg"])


img2,pr2,d2=extraercaractersiticas(imagen2)

if img is None or img2 is None:
    print("Error al cargar imagen")
else:
    similitud,caracteristicas= compararImagenes(pr,d,pr2,d2)
    
    print("puntos de referencia imagen 1",len(pr))
    print("puntos de referencia imagen 2",len(pr2))
    print("Caracteristicas",len(caracteristicas))
    print("similitudes",similitud)
    cv2.putText(img,"Num. DE OBJETOS ES :"+str(len(lista)),(25,25),cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2,cv2.LINE_AA)   
    
    resultado=cv2.drawMatches(img,pr,img2,pr2,caracteristicas,None,flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS)
    if similitud >0.5 and len(caracteristicas)>30:
        print("son el mismo objeto")
    else:
        print("No son el mismo objeto ")

#img2 = cv2.imread(imagen2)
cv2.namedWindow("Resultado",cv2.WINDOW_NORMAL)
cv2.imshow("Resultado", resultado)
cv2.namedWindow("imagen1",cv2.WINDOW_NORMAL)
cv2.imshow("imagen1", img )
cv2.namedWindow("imagen2",cv2.WINDOW_NORMAL)
cv2.imshow("imagen2", img2)
cv2.waitKey()
cv2.destroyAllWindows()
'''import cv2
# Importa OpenCV para procesamiento de imágenes

import easygui as vent
# Importa EasyGUI para abrir ventanas de selección de archivos


def extraercaractersiticas(imagen):
# Función que extrae características de una imagen

    img = cv2.imread(imagen)
    # Lee la imagen desde la ruta proporcionada

    img = cv2.resize(img,(600,600))
    # Cambia el tamaño de la imagen a 600x600 píxeles

    copia = img.copy()
    # Crea una copia de la imagen para procesarla

    copia = cv2.cvtColor(copia,cv2.COLOR_BGR2GRAY)
    # Convierte la imagen a escala de grises

    sift = cv2.SIFT_create(nfeatures=150)
    # Crea el detector SIFT
    # nfeatures=150 limita el número máximo de puntos clave

    pr, d = sift.detectAndCompute(copia,None)
    # detectAndCompute:
    # pr → puntos clave (keypoints)
    # d → descriptores (vectores que describen cada punto)

    return img, pr, d
    # Regresa la imagen original, los puntos clave y los descriptores


def compararImagenes(pr,d,pr2,d2):
# Función para comparar dos imágenes usando sus características

    bf = cv2.BFMatcher()
    # Crea un comparador de descriptores llamado Brute Force Matcher

    coinsidencias = bf.knnMatch(d,d2,k=2)
    # Busca coincidencias entre los descriptores
    # k=2 significa que busca las 2 coincidencias más cercanas

    caracteristicas = []
    # Lista para guardar las coincidencias buenas

    for a in coinsidencias:
    # Recorre todas las coincidencias encontradas

        if len(a) == 2:
        # Verifica que existan dos coincidencias

            c,b = a
            # c → coincidencia más cercana
            # b → segunda coincidencia más cercana

            if c.distance < 0.6 * b.distance:
            # Test de Lowe (ratio test)
            # Filtra coincidencias malas comparando distancias

                caracteristicas.append(c)
                # Guarda la coincidencia buena

    if max(len(pr),len(pr2)) > 0:
    # Verifica que existan puntos clave

        similitud = len(caracteristicas)/min(len(pr),len(pr2))
        # Calcula la similitud entre las imágenes

    else:
        similitud = 0
        # Si no hay puntos clave la similitud es 0

    return similitud, caracteristicas
    # Regresa el valor de similitud y las coincidencias válidas


# -------------------------------------------------------

imagen1 = vent.fileopenbox(msg="Abrir Imagen", title="Abrie",
                           default="",filetypes=["*.jpg"])
# Abre una ventana para seleccionar la primera imagen

img,pr,d = extraercaractersiticas(imagen1)
# Extrae características de la imagen 1


imagen2 = vent.fileopenbox(msg="Abrir Imagen", title="Abrie",
                           default="",filetypes=["*.jpg"])
# Abre una ventana para seleccionar la segunda imagen

img2,pr2,d2 = extraercaractersiticas(imagen2)
# Extrae características de la imagen 2


# -------------------------------------------------------

if img is None or img2 is None:
# Verifica si alguna imagen no se cargó correctamente

    print("Error al cargar imagen")

else:
    similitud,caracteristicas = compararImagenes(pr,d,pr2,d2)
    # Compara las dos imágenes usando sus características

    print("puntos de referencia imagen 1",len(pr))
    # Muestra cuántos puntos clave tiene la imagen 1

    print("puntos de referencia imagen 2",len(pr2))
    # Muestra cuántos puntos clave tiene la imagen 2

    print("Caracteristicas",len(caracteristicas))
    # Muestra cuántas coincidencias buenas se encontraron

    print("similitudes",similitud)
    # Imprime el valor de similitud calculado

    # ESTA LÍNEA TIENE UN ERROR EN TU CÓDIGO
    # lista no existe en este programa
    # cv2.putText(img,"Num. DE OBJETOS ES :"+str(len(lista)),...)

    resultado = cv2.drawMatches(
        img,pr,img2,pr2,caracteristicas,None,
        flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
    )
    # Dibuja las coincidencias entre ambas imágenes

    if similitud > 0.5 and len(caracteristicas) > 30:
    # Condición para considerar que las imágenes contienen el mismo objeto

        print("son el mismo objeto")

    else:
        print("No son el mismo objeto ")


# -------------------------------------------------------

cv2.namedWindow("Resultado",cv2.WINDOW_NORMAL)
# Crea una ventana redimensionable

cv2.imshow("Resultado", resultado)
# Muestra las coincidencias entre las imágenes

cv2.namedWindow("imagen1",cv2.WINDOW_NORMAL)
# Ventana para la primera imagen

cv2.imshow("imagen1", img)

cv2.namedWindow("imagen2",cv2.WINDOW_NORMAL)
# Ventana para la segunda imagen

cv2.imshow("imagen2", img2)

cv2.waitKey()
# Espera a que el usuario presione una tecla

cv2.destroyAllWindows()
# Cierra todas las ventanas'''