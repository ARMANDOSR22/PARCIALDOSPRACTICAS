import pyttsx3
voz= pyttsx3.init()
voces= voz.getProperty('voices')
voz.setProperty('rate',150)
voz.setProperty('volume',100)
voz.setProperty('voice',voces[0].id)
voz.say("cuando me deje de oler el culo me lo quito ")
voz.runAndWait()

'''import pyttsx3
# Importa la librería pyttsx3 que permite convertir texto en voz

voz = pyttsx3.init()
# Inicializa el motor de voz del sistema

voces = voz.getProperty('voices')
# Obtiene la lista de voces disponibles en el sistema operativo

voz.setProperty('rate',150)
# Configura la velocidad de la voz
# 150 significa una velocidad moderada al hablar

voz.setProperty('volume',100)
# Configura el volumen de la voz
# Normalmente el rango es de 0 a 1, dependiendo del sistema

voz.setProperty('voice',voces[0].id)
# Selecciona la voz que se usará
# voces[0] generalmente corresponde a la primera voz disponible

voz.say("cuando me deje de oler el culo me lo quito ")
# Texto que el motor de voz va a pronunciar

voz.runAndWait()
# Ejecuta el motor de voz y reproduce el mensaje
# El programa espera hasta que termine de hablar'''