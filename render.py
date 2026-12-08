"""Compone el vídeo vertical de Miguel y sintetiza su pista instrumental."""
import json
import subprocess
import wave
from functools import cache
from math import cos, pi, radians, sin
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from tiro_parabolico import GRAVEDAD, VELOCIDAD, medir, trayectoria

RAIZ = Path(__file__).resolve().parent
VIDEO = RAIZ / "video"
ANCHO, ALTO, FPS = 1080, 1920, 30
ORIGEN = (126, 1310)
ESCALA = 19
FONDO = "#0c131b"
CLARO = "#f2f1e9"
SUAVE = "#b9c9d6"
ORO = "#efd591"
CURVAS = [trayectoria(angulo) for angulo in range(91)]
MEDIDAS = [medir(puntos) for puntos in CURVAS]
COLORES = {
    0: (89, 147, 255), 12: (70, 188, 255), 23: (65, 226, 206),
    45: (129, 245, 126), 58: (168, 137, 255),
    79: (228, 123, 245), 90: (255, 115, 189),
}


@cache
def fuente(tamano, estilo="regular"):
    """Devuelve una fuente local del tamaño en píxeles y estilo pedidos."""
    rutas = {
        "regular": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "negrita": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "mono": "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
    }
    return ImageFont.truetype(rutas[estilo], tamano)


@cache
def color(angulo):
    """Interpola el color RGB de la trayectoria a partir del ángulo en grados."""
    for a, b in zip(COLORES, list(COLORES)[1:]):
        if angulo <= b:
            f = (angulo - a) / (b - a)
            return tuple(round(x + f * (y - x)) for x, y in zip(COLORES[a], COLORES[b]))
    return COLORES[90]


def pantalla(x, y):
    """Convierte coordenadas en metros a píxeles mediante una escala común."""
    return ORIGEN[0] + ESCALA * x, ORIGEN[1] - ESCALA * y


def numero(valor):
    """Devuelve un número redondeado a tres decimales con coma decimal."""
    return f"{valor:.3f}".replace(".", ",")


def angulo_en(indice):
    """Devuelve el ángulo del fotograma durante el barrido y la pausa final."""
    return min(90, max(0, (indice - 14 * FPS) * 91 // (24 * FPS)))


PANTALLA = [[pantalla(x, y) for _, x, y in puntos] for puntos in CURVAS]
LINEAS = (RAIZ / "tiro_parabolico.py").read_text().splitlines()


def base():
    """Prepara el fondo RGB y coloca el logo v2 en la cabecera del vídeo."""
    imagen = Image.new("RGB", (ANCHO, ALTO), FONDO)
    logo = Image.open(RAIZ / "assets/logo-v2.png").convert("RGBA")
    logo.thumbnail((118, 118), Image.Resampling.LANCZOS)
    imagen.paste(logo, (75, 160), logo)
    dibujo = ImageDraw.Draw(imagen)
    dibujo.text((217, 186), "REOX LAB", font=fuente(43, "negrita"), fill=ORO)
    dibujo.line((75, 306, 1005, 306), fill="#384754", width=2)
    dibujo.text((75, 1660), "Simulado con Python", font=fuente(29), fill=SUAVE)
    return imagen


BASE = base()


def panel_codigo(imagen, indice):
    """Desplaza todas las líneas del archivo real durante los primeros 12 s."""
    dibujo = ImageDraw.Draw(imagen)
    dibujo.text((75, 368), "Miguel, el proyectil", font=fuente(70, "negrita"), fill=CLARO)
    dibujo.rounded_rectangle((75, 524, 1005, 1519), radius=24, fill="#15212d")
    dibujo.text((106, 558), "tiro_parabolico.py", font=fuente(32, "mono"), fill=ORO)
    dibujo.line((106, 624, 974, 624), fill="#415664", width=2)
    panel = Image.new("RGB", (882, 848), "#15212d")
    texto = ImageDraw.Draw(panel)
    alto_linea = 43
    recorrido = max(0, len(LINEAS) * alto_linea - 798)
    desplazamiento = round(recorrido * min(1, max(0, (indice / FPS - 1) / 9)))
    for n, linea in enumerate(LINEAS):
        y = 18 + alto_linea * n - desplazamiento
        texto.text((4, y), f"{n + 1:2}", font=fuente(20, "mono"), fill="#90a6b7")
        tinta = "#99c8a8" if '"""' in linea or "#" in linea else CLARO
        texto.text((52, y), linea, font=fuente(21, "mono"), fill=tinta)
    imagen.paste(panel, (99, 645))


def ploteo(dibujo, indice, angulo):
    """Traza suelo, cuadrícula, curvas acumuladas, cañón y posiciones sucesivas."""
    for x in range(0, 46, 10):
        px, _ = pantalla(x, 0)
        dibujo.line((px, 883, px, 1310), fill="#263540", width=2)
        dibujo.text((px, 1340), f"{x}", anchor="mt", font=fuente(23), fill=SUAVE)
    for y in (5, 10, 15, 20):
        _, py = pantalla(0, y)
        dibujo.line((126, py, 972, py), fill="#263540", width=2)
        dibujo.text((110, py), str(y), anchor="rm", font=fuente(22), fill=SUAVE)
    dibujo.text((80, 858), "y (m)", font=fuente(25), fill=SUAVE)
    dibujo.text((970, 1370), "x (m)", anchor="ra", font=fuente(25), fill=SUAVE)
    dibujo.line((126, 1310, 972, 1310), fill="#82919c", width=3)
    if indice >= 14 * FPS:
        for anterior in range(angulo):
            tenue = tuple(round(22 + c * 0.34) for c in color(anterior))
            dibujo.line(PANTALLA[anterior], fill=tenue, width=2)
        dibujo.line(PANTALLA[angulo], fill=color(angulo), width=5)
    theta = radians(angulo)
    ox, oy = ORIGEN
    punta = (ox + 42 * cos(theta), oy - 42 * sin(theta))
    dibujo.line((ORIGEN, punta), fill="#8997a2", width=17)
    dibujo.ellipse((ox - 13, oy - 13, ox + 13, oy + 13), fill="#c1cbd2")
    if indice >= 14 * FPS:
        muestras = PANTALLA[angulo]
        indices = [0] if angulo == 0 else [min(160, k + indice % 8) for k in range(19, 157, 20)]
        for k in indices:
            x, y = muestras[k]
            for radio, factor in ((11, 0.43), (7, 0.8), (4, 1)):
                tinta = tuple(round(c * factor) for c in color(angulo))
                dibujo.ellipse((x - radio, y - radio, x + radio, y + radio), fill=tinta)


def simulacion(imagen, indice):
    """Dibuja el HUD en vivo y compone la tarjeta durante los últimos 3 s."""
    dibujo = ImageDraw.Draw(imagen)
    angulo = angulo_en(indice)
    alcance, altura, _ = MEDIDAS[angulo]
    dibujo.text((75, 355), "Miguel, el proyectil", font=fuente(57, "negrita"), fill=CLARO)
    dibujo.text((75, 436), f"θ = {angulo}°", font=fuente(126, "negrita"), fill=color(angulo))
    dibujo.line((75, 599, 1005, 599), fill="#30414f", width=4)
    dibujo.line((75, 599, 75 + 930 * angulo / 90, 599), fill=color(angulo), width=4)
    if indice >= 14 * FPS:
        for x, etiqueta, valor in ((75, "Alcance horizontal", alcance), (555, "Altura máxima", altura)):
            dibujo.text((x, 636), etiqueta, font=fuente(32), fill=SUAVE)
            dibujo.text((x, 687), f"{numero(valor)} m", font=fuente(60, "negrita"), fill=CLARO)
    ploteo(dibujo, indice, angulo)
    dibujo.text((75, 1430), "x(t) = v₀ cos(θ) t", font=fuente(34), fill=CLARO)
    dibujo.text((75, 1485), "y(t) = v₀ sin(θ) t − ½gt²", font=fuente(34), fill=CLARO)
    dibujo.text((75, 1550), f"v₀ = {VELOCIDAD:g} m/s    ·    g = 9,81 m/s²    ·    h₀ = 0 m",
                font=fuente(30), fill=SUAVE)
    if indice >= 42 * FPS:
        dibujo.rounded_rectangle((69, 813, 1011, 1615), radius=32, fill="#172533", outline=ORO, width=2)
        maximo, _, _ = MEDIDAS[45]
        dibujo.text((112, 891), "Miguel vuelve al cañón", font=fuente(61, "negrita"), fill=CLARO)
        dibujo.text((112, 1010), f"45°   ·   {numero(maximo)} m de alcance", font=fuente(42), fill=color(45))
        dibujo.text((112, 1080), f"90°   ·   {alcance:g} m de alcance", font=fuente(42), fill=color(90))
        dibujo.text((112, 1150), f"         {numero(altura)} m de altura", font=fuente(42), fill=color(90))
        dibujo.line((112, 1292, 968, 1292), fill="#4d605f", width=2)
        dibujo.text((112, 1354), "Ciencia y tecnología sin humo", font=fuente(43, "negrita"), fill=ORO)
        dibujo.text((112, 1432), "@reoxlab  ·  Suscríbete", font=fuente(38), fill=CLARO)


def fotograma(indice):
    """Devuelve la imagen RGB de un fotograma numerado desde cero a 30 fps."""
    imagen = BASE.copy()
    if indice < 12 * FPS:
        panel_codigo(imagen, indice)
    else:
        simulacion(imagen, indice)
    return imagen


def audio(destino):
    """Escribe 45 s de audio instrumental propio en PCM mono de 48 kHz."""
    frecuencia = 48000
    pista = np.zeros(45 * frecuencia)
    pulso = 0.5
    notas = (48, 55, 60, 62, 57, 55, 52, 55)
    for k in range(90):
        inicio = round(k * pulso * frecuencia)
        t = np.arange(round(pulso * frecuencia)) / frecuencia
        f = 440 * 2 ** ((notas[k % len(notas)] - 69) / 12)
        ataque = np.minimum(1, t / 0.014)
        tono = np.sin(2 * pi * f * t) + 0.23 * np.sin(4 * pi * f * t)
        golpe = np.sin(2 * pi * (49 * t + 2 * (1 - np.exp(-32 * t))))
        pista[inicio:inicio + len(t)] += ataque * (
            0.17 * tono * np.exp(-8 * t) + 0.15 * golpe * np.exp(-21 * t)
        ) * np.clip((pulso - t) / 0.035, 0, 1)
    pista *= np.minimum(1, np.arange(len(pista))[::-1] / (0.65 * frecuencia))
    with wave.open(str(destino), "wb") as archivo:
        archivo.setparams((1, 2, frecuencia, 0, "NONE", ""))
        archivo.writeframes((pista * 32767).astype("<i2").tobytes())


def renderizar():
    """Codifica el MP4 y guarda la tabla completa de mediciones del render."""
    VIDEO.mkdir(exist_ok=True)
    onda = VIDEO / "audio-cc0.wav"
    audio(onda)
    destino = VIDEO / "tiro-parabolico-9x16-v100.mp4"
    temporal = destino.with_suffix(".tmp.mp4")
    comando = [
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ANCHO}x{ALTO}", "-r", str(FPS),
        "-i", "-", "-i", str(onda), "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "18", "-threads", "3", "-pix_fmt", "yuv420p", "-c:a", "aac",
        "-b:a", "128k", "-movflags", "+faststart", str(temporal),
    ]
    with subprocess.Popen(comando, stdin=subprocess.PIPE) as proceso:
        for indice in range(45 * FPS):
            proceso.stdin.write(fotograma(indice).tobytes())
        proceso.stdin.close()
        if proceso.wait():
            raise RuntimeError("Falló la codificación del MP4")
    temporal.replace(destino)
    datos = [
        dict(angulo_deg=a, alcance_m=r, altura_m=h, tiempo_s=t)
        for a, (r, h, t) in enumerate(MEDIDAS)
    ]
    (VIDEO / "mediciones.json").write_text(json.dumps(datos, indent=2) + "\n")


if __name__ == "__main__":
    renderizar()
