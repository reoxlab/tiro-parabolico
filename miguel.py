"""Tiro parabólico sin aire, con salida y llegada al suelo."""
from math import cos, radians, sin

VELOCIDAD = 20.0  # m/s
GRAVEDAD = 9.81   # m/s²


def trayectoria(angulo, intervalos=160):
    """Devuelve (t, x, y) en s y m para un ángulo en grados.

    Los intervalos pares incluyen el ápice.
    A 0° el vuelo se reduce al punto de partida, con t = 0.
    """
    radianes = radians(angulo)
    vx = VELOCIDAD * cos(radianes) if angulo != 90 else 0.0
    vy = VELOCIDAD * sin(radianes)
    duracion = 2 * vy / GRAVEDAD
    puntos = []
    for paso in range(intervalos + 1):
        t = duracion * paso / intervalos
        x = vx * t
        y = (vy - GRAVEDAD * t / 2) * t
        puntos.append((t, x, y))
    return puntos


def medir(puntos):
    """Mide alcance y altura (m) y duración (s) de los puntos."""
    tiempo, alcance, _ = puntos[-1]
    return alcance, max(y for _, _, y in puntos), tiempo
