import yt_dlp


def descargar_mi_musica(url):

    nombre_de_musica = "El_clavo_remix"

    opciones = {
        'format': 'bestaudio/best',
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': f'{nombre_de_musica}.%(ext)s',
        # Ruta donde se instaló FFmpeg
        'ffmpeg_location': 'C:/ProgramData/chocolatey/bin/ffmpeg.exe',
    }

    print(f"--- Iniciando descarga de: {url} ---")

    with yt_dlp.YoutubeDL(opciones) as ydl:
        ydl.download([url])

    print(f"--- ¡Descarga de '{nombre_de_musica}' completada! ---")


if __name__ == "__main__":
    url_usuario = "https://www.youtube.com/watch?v=uHgbcxMab1I"
    descargar_mi_musica(url_usuario)
