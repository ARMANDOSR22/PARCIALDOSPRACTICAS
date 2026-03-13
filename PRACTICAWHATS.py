#640x480
#1280x720
#1920x1080
import threading
import cv2
import pyttsx3
import datetime
hoy = datetime.datetime.now().second
def hablar():
    voz=pyttsx3.init()
    voces = voz.getProperty('voices')
    voz.setProperty('rate',150)
    voz.setProperty('volume',1)
    voz.setProperty('voice',voces[2].id)
    voz.say("grabacion inciada")
    voz.runAndWait()
    
def grabar():
    camara=cv2.VideoCapture(0)
    salida=cv2.VideoWriter('video'+str(hoy)+'.avi',
                           cv2.VideoWriter_fourcc(*'XVID'),
                           20.0,(640,480))
    while(camara.isOpened()):
        f,frame = camara.read()
        if f == True:
            frame=cv2.flip(frame,1)
            cv2.imshow("Frame",frame)
            salida.write(frame)
            key=cv2.waitKey(1)
            if key == ord('a'):
                break
            else:
                break
    camara.release()
    salida.release()
    cv2.destroyAllWindows()
    
    hilo=threading.Thread(target=hablar)
    hilo2= threading.Thread(target=grabar)
    hilo.start()
    hilo2.star()
    hilo.join()
    hilo2.join()
    '''#640x480                # Resolución de video básica (ancho x alto)
#1280x720               # Resolución HD
#1920x1080              # Resolución Full HD

import threading        # Librería para trabajar con hilos (ejecutar varias tareas al mismo tiempo)
import cv2              # Librería OpenCV para manejo de cámara, imágenes y video
import pyttsx3          # Librería para convertir texto a voz
import datetime         # Librería para trabajar con fecha y hora

hoy = datetime.datetime.now().second   # Obtiene el segundo actual del sistema para usarlo en el nombre del video

def hablar():                          # Se define la función hablar() que hará que la computadora diga algo
    voz=pyttsx3.init()                 # Inicializa el motor de voz
    voces = voz.getProperty('voices')  # Obtiene la lista de voces disponibles en el sistema
    voz.setProperty('rate',150)        # Ajusta la velocidad de la voz (150 es una velocidad media)
    voz.setProperty('volume',1)        # Ajusta el volumen (1 es el máximo)
    voz.setProperty('voice',voces[2].id) # Selecciona una voz específica de la lista (la tercera voz)
    voz.say("grabacion inciada")       # Indica el texto que el sistema debe decir
    voz.runAndWait()                   # Ejecuta la voz y espera hasta que termine de hablar
    
def grabar():                          # Se define la función grabar() que se encargará de grabar el video
    camara=cv2.VideoCapture(0)         # Abre la cámara del equipo (0 = cámara principal)
    
    salida=cv2.VideoWriter('video'+str(hoy)+'.avi', # Crea el archivo de video con nombre video + segundo actual
                           cv2.VideoWriter_fourcc(*'XVID'), # Define el códec de compresión de video
                           20.0,(640,480)) # Define 20 cuadros por segundo y resolución de 640x480
    
    while(camara.isOpened()):          # Bucle que se ejecuta mientras la cámara esté abierta
        f,frame = camara.read()        # Captura un frame de la cámara
        
        if f == True:                  # Si el frame fue capturado correctamente
            frame=cv2.flip(frame,1)    # Voltea la imagen horizontalmente (efecto espejo)
            
            cv2.imshow("Frame",frame)  # Muestra el video en una ventana llamada "Frame"
            
            salida.write(frame)        # Guarda el frame en el archivo de video
            
            key=cv2.waitKey(1)         # Espera 1 milisegundo para detectar si se presiona una tecla
            
            if key == ord('a'):        # Si se presiona la tecla "a"
                break                  # Se detiene la grabación
            
            else:                      # Si se presiona cualquier otra cosa
                break                  # También rompe el ciclo (esto hace que solo grabe un frame)
    
    camara.release()                   # Libera la cámara
    salida.release()                   # Cierra el archivo de video
    cv2.destroyAllWindows()            # Cierra todas las ventanas de OpenCV
    
    hilo=threading.Thread(target=hablar) # Crea un hilo para ejecutar la función hablar()
    
    hilo2= threading.Thread(target=grabar) # Crea otro hilo para ejecutar la función grabar()
    
    hilo.start()                       # Inicia el hilo que ejecuta la función hablar()
    
    hilo2.star()                       # ERROR: debería ser start(), aquí intentaría iniciar el segundo hilo
    
    hilo.join()                        # Hace que el programa espere a que termine el hilo hablar()
    
    hilo2.join()                       # Hace que el programa espere a que termine el hilo grabar()'''