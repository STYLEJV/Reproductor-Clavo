import time    # Para manejar los tiempos de espera
import sys     # Para controlar lo que sale en la terminal
import os      # Para limpiar la pantalla y manejar rutas
import pygame  # La herramienta estrella para reproducir música

# ============== Ajuste de la cancion

archivo_cancion = "El_clavo_remix.mp3"
tiempo_inicio = 27  # Tiempo en segundos para empezar a reproducir

# Escritura animada


def animar_frase(texto, velocidad, color):
    sys.stdout.write(color)

    for caracter in texto:
        sys.stdout.write(caracter)
        sys.stdout.flush()   # "Empuja" el texto a la pantalla de inmediato
        time.sleep(velocidad)  # Pausa entre cada letra

    sys.stdout.write("\033[0m")  # Resetear color al terminar la frase
    print()  # un salto de línea para la siguiente frase

# estructura de la letra


# Lista de colores ANSI p
CYAN = "\033[96m"
VERDE = "\033[92m"
AMARILLO = "\033[93m"
MAGENTA = "\033[95m"


# (Frase, velocidad_letra, pausa_al_final, color).
letras_sincronizadas = [
    ("Si esta noche tu novio te bota", 0.08, 1.0, CYAN),
    ("Dile que tú no estás sola", 0.07, 2.0, VERDE),
    ("Que tú estás conmigo, que yo sí te cuido", 0.05, 1.0, AMARILLO),
    ("No como ese idiota", 0.05, 1.0, MAGENTA),
    ("Si esta noche tu novio te bota", 0.09, 0.8, CYAN),
    ("Dile que tú no estás sola", 0.09, 0.8, VERDE),
    ("Que yo soy el clavo que saca a ese clavo", 0.06, 0.8, AMARILLO),
    ("Y dile que se joda", 0.09, 2.0, MAGENTA),
    ("Yo llevo la cuenta, esta es la quinta vez", 0.06, 0.8, CYAN),
    ("Pero, yo no entiendo por qué no lo ves", 0.06, 0.8, VERDE),
    ("Tú estás demasiado buena para estar con él", 0.06, 0.05, AMARILLO),
    ("Tremenda mujer, para estar con él", 0.06, 0.8, MAGENTA),
    ("Y si te busca a las cuatro y veinte es porque te llama borracho", 0.03, 0.8, CYAN),
    ("Ahora te quiere, pero mañana vuelve a hacerte daño", 0.04, 0.8, VERDE),
    ("Por ese bobo no llores, deja que yo te enamore", 0.06, 0.8, AMARILLO),
]


# Show
def ejecutar_karaoke():
    # 1. Ocultar el cursor (comando mágico de terminal)
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()
    # Limpiar la pantalla según el sistema (Windows o Mac/Linux)
    os.system("cls" if os.name == "nt" else "clear")

    # Inicializar Pygame y la música
    pygame.mixer.init()
    pygame.mixer.music.load(archivo_cancion)
    pygame.mixer.music.play(start=tiempo_inicio)

    print("\n--- INICIANDO REPRODUCCIÓN ---\n")

    # Recorrer nuestra lista de letras
    for frase, vel, pausa, color in letras_sincronizadas:
        animar_frase(frase, vel, color)
        time.sleep(pausa)  # Tiempo de espera antes de la siguiente frase
        # volvemos a mostrar el cursor:
        # sys.stdout.write("\033[?25h")
        # sys.stdout.flush()


if __name__ == "__main__":
    try:
        ejecutar_karaoke()
    except KeyboardInterrupt:
        # Si presionas Ctrl+C, el programa se detiene limpiamente
        pygame.mixer.music.stop()
        print("\n\nKaraoke detenido.")
