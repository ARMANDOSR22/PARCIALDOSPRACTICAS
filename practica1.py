from tkinter import messagebox
import cv2
import easygui as vent
ib = False
ig = False
im = False
iq = False
imagen = vent.fileopenbox(msg="Abrir Imagen", title="Abrie",
                           default="",filetypes=["*.jpg"])
img = cv2.imread(imagen)
#blur  suavisa los bordes y elimina ruido
imgblur = cv2.blur(img,(16,16))
cv2.namedWindow("VentanaBlur",cv2.WINDOW_NORMAL)
cv2.imshow("VentanaBlur", imgblur)
#GaussianBlur 
imgGaus = cv2.GaussianBlur(img, (5,5), 6)
cv2.namedWindow("VentanaGaus",cv2.WINDOW_NORMAL)
cv2.imshow("VentanaGaus", imgGaus)
#medianBlur
imgmedian = cv2.medianBlur(img,5)
cv2.namedWindow("VentanaMedian",cv2.WINDOW_NORMAL)
cv2.imshow("VentanaMedian", imgmedian)
#equalizeHist
imgris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
imgequa = cv2.equalizeHist(imgris)
cv2.namedWindow("VentanaEqua",cv2.WINDOW_NORMAL)
cv2.imshow("VentanaEqua", imgequa)
cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)
cv2.imshow("Ventana", img)
while(True):
    key = cv2.waitKey()
    if key == ord("b") and ib==False:
        archivo = vent.filesavebox(msg="Guardar Imagen Blur", title="GuardarBlur",
                                   default="",filetypes=["*.jpg"])
        ib = True
        cv2.imwrite(archivo,imgblur)
        vent.msgbox(msg="imagen guardada",title="Error")
    elif key == ord("b") and ib==True:
        #messagebox.showerror("La imagen ya se guardo","Error")
        vent.msgbox(msg="la imagen ya se guardo",title="Error")
    if key == ord("g") and ig==False:
        archivo = vent.filesavebox(msg="Guardar Imagen Gauss", title="GuardarGauss",
                                   default="",filetypes=["*.jpg"])
        cv2.imwrite(archivo,imgGaus)
        ig = True
    elif key == ord("g") and ig==True:
        messagebox.showerror("La imagen ya se guardo","Error")
    if key == ord("m") and im==False:
        archivo = vent.filesavebox(msg="Guardar Imagen Median", title="GuardarMedian",
                                   default="",filetypes=["*.jpg"])
        cv2.imwrite(archivo,imgmedian)
        im = True
    elif key == ord("m") and im==True:
        messagebox.showerror("La imagen ya se guardo","Error")
        
    if key == ord("e") and iq==False:
        archivo = vent.filesavebox(msg="Guardar Imagen Equa", title="GuardarEqua",
                                   default="",filetypes=["*.jpg"])
        cv2.imwrite(archivo,imgequa)
        iq=True
    elif key == ord("e") and iq==True:
        messagebox.showerror("La imagen ya se guardo","Error")
        
    if key==ord("s"):
        vent.msgbox(msg="salir",title="Correcto")
        break
    
cv2.waitKey()
cv2.destroyAllWindows()


'''from tkinter import messagebox   # Importa messagebox de tkinter para mostrar ventanas de error
import cv2                       # Importa OpenCV para procesamiento de imágenes
import easygui as vent           # Importa EasyGUI para crear ventanas simples de abrir/guardar archivos

ib = False   # Variable para saber si la imagen blur ya fue guardada
ig = False   # Variable para saber si la imagen gaussian ya fue guardada
im = False   # Variable para saber si la imagen median ya fue guardada
iq = False   # Variable para saber si la imagen equalizada ya fue guardada

# Abre una ventana para seleccionar una imagen
imagen = vent.fileopenbox(
    msg="Abrir Imagen",       # Mensaje que aparece en la ventana
    title="Abrie",            # Título de la ventana
    default="",               # Ruta por defecto
    filetypes=["*.jpg"]       # Solo permite abrir archivos JPG
)

img = cv2.imread(imagen)   # Lee la imagen seleccionada

# ----------------------------------------------------
# FILTRO BLUR (PROMEDIO)
# suaviza los bordes y elimina ruido
imgblur = cv2.blur(img,(16,16))  
# Aplica un filtro promedio usando una matriz de 16x16

cv2.namedWindow("VentanaBlur",cv2.WINDOW_NORMAL)  
# Crea una ventana redimensionable

cv2.imshow("VentanaBlur", imgblur)  
# Muestra la imagen con filtro blur

# ----------------------------------------------------
# FILTRO GAUSSIANO
imgGaus = cv2.GaussianBlur(img, (5,5), 6)  
# Aplica un filtro Gaussiano
# (5,5) es el tamaño del kernel
# 6 es la desviación estándar del filtro

cv2.namedWindow("VentanaGaus",cv2.WINDOW_NORMAL)  
# Crea una ventana redimensionable

cv2.imshow("VentanaGaus", imgGaus)  
# Muestra la imagen con filtro gaussiano

# ----------------------------------------------------
# FILTRO MEDIAN
imgmedian = cv2.medianBlur(img,5)  
# Aplica un filtro de mediana
# Este filtro es bueno para eliminar ruido tipo "sal y pimienta"

cv2.namedWindow("VentanaMedian",cv2.WINDOW_NORMAL)  
# Crea una ventana redimensionable

cv2.imshow("VentanaMedian", imgmedian)  
# Muestra la imagen con filtro median

# ----------------------------------------------------
# ECUALIZACIÓN DE HISTOGRAMA

imgris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  
# Convierte la imagen a escala de grises

imgequa = cv2.equalizeHist(imgris)  
# Mejora el contraste de la imagen usando ecualización de histograma

cv2.namedWindow("VentanaEqua",cv2.WINDOW_NORMAL)  
# Crea una ventana redimensionable

cv2.imshow("VentanaEqua", imgequa)  
# Muestra la imagen ecualizada

# ----------------------------------------------------
# MUESTRA LA IMAGEN ORIGINAL

cv2.namedWindow("Ventana",cv2.WINDOW_NORMAL)  
# Crea una ventana para la imagen original

cv2.imshow("Ventana", img)  
# Muestra la imagen original

# ----------------------------------------------------
# BUCLE PRINCIPAL

while(True):  
# Bucle infinito para esperar que el usuario presione teclas

    key = cv2.waitKey()  
    # Espera hasta que el usuario presione una tecla

# ----------------------------------------------------
# GUARDAR IMAGEN BLUR

    if key == ord("b") and ib==False:  
    # Si se presiona la tecla "b" y la imagen no se ha guardado

        archivo = vent.filesavebox(
            msg="Guardar Imagen Blur",
            title="GuardarBlur",
            default="",
            filetypes=["*.jpg"]
        )
        # Abre ventana para elegir dónde guardar la imagen

        ib = True   # Marca que ya fue guardada

        cv2.imwrite(archivo,imgblur)  
        # Guarda la imagen blur

        vent.msgbox(msg="imagen guardada",title="Error")  
        # Muestra mensaje de confirmación

    elif key == ord("b") and ib==True:  
    # Si se presiona "b" otra vez

        vent.msgbox(msg="la imagen ya se guardo",title="Error")  
        # Muestra mensaje de que ya se guardó

# ----------------------------------------------------
# GUARDAR IMAGEN GAUSSIANA

    if key == ord("g") and ig==False:  
    # Si se presiona "g" y no se ha guardado

        archivo = vent.filesavebox(
            msg="Guardar Imagen Gauss",
            title="GuardarGauss",
            default="",
            filetypes=["*.jpg"]
        )

        cv2.imwrite(archivo,imgGaus)  
        # Guarda la imagen con filtro gaussiano

        ig = True   # Marca que ya se guardó

    elif key == ord("g") and ig==True:  
        messagebox.showerror("La imagen ya se guardo","Error")  
        # Muestra error si intenta guardarla otra vez

# ----------------------------------------------------
# GUARDAR IMAGEN MEDIAN

    if key == ord("m") and im==False:  
    # Si presiona "m" y no se ha guardado

        archivo = vent.filesavebox(
            msg="Guardar Imagen Median",
            title="GuardarMedian",
            default="",
            filetypes=["*.jpg"]
        )

        cv2.imwrite(archivo,imgmedian)  
        # Guarda la imagen con filtro median

        im = True

    elif key == ord("m") and im==True:  
        messagebox.showerror("La imagen ya se guardo","Error")

# ----------------------------------------------------
# GUARDAR IMAGEN ECUALIZADA

    if key == ord("e") and iq==False:  
    # Si presiona "e" y no se ha guardado

        archivo = vent.filesavebox(
            msg="Guardar Imagen Equa",
            title="GuardarEqua",
            default="",
            filetypes=["*.jpg"]
        )

        cv2.imwrite(archivo,imgequa)  
        # Guarda la imagen ecualizada

        iq=True

    elif key == ord("e") and iq==True:  
        messagebox.showerror("La imagen ya se guardo","Error")

# ----------------------------------------------------
# SALIR DEL PROGRAMA

    if key==ord("s"):  
    # Si presiona la tecla "s"

        vent.msgbox(msg="salir",title="Correcto")  
        # Muestra mensaje de salida

        break  
        # Termina el bucle

# ----------------------------------------------------

cv2.waitKey()  
# Espera una tecla antes de cerrar

cv2.destroyAllWindows()  
# Cierra todas las ventanas de OpenCV'''