"""Verifica el modelo, el barrido y los elementos gráficos de Miguel."""
import math
import unittest

from tiro_parabolico import medir, trayectoria
from render import COLORES, FPS, ORIGEN, angulo_en, color, fotograma, fuente, LINEAS


class PruebasMiguel(unittest.TestCase):
    """Comprueba las trayectorias con las referencias analíticas del SPEC."""

    def test_posiciones(self):
        """Compara cada posición en metros con las ecuaciones paramétricas."""
        for a in range(91):
            rad = math.radians(a)
            for t, x, y in trayectoria(a):
                self.assertAlmostEqual(x, 20 * math.cos(rad) * t)
                self.assertAlmostEqual(y, 20 * math.sin(rad) * t - 4.905 * t**2)

    def test_alcances(self):
        """Revisa los siete alcances de referencia y el máximo a 45°."""
        alcances = [medir(trayectoria(a))[0] for a in range(91)]
        for a, r in zip((0, 15, 30, 45, 60, 75, 90), (0, 20.387, 35.312, 40.775, 35.312, 20.387, 0)):
            self.assertAlmostEqual(alcances[a], r, places=3)
        self.assertEqual(alcances.index(max(alcances)), 45)

    def test_alturas_y_tiempos(self):
        """Revisa los ápices en metros y los tiempos de vuelo en segundos."""
        alturas = [medir(trayectoria(a))[1] for a in range(91)]
        self.assertAlmostEqual(alturas[45], 10.194, places=3)
        self.assertAlmostEqual(alturas[90], 20.387, places=3)
        self.assertEqual(alturas.index(max(alturas)), 90)
        self.assertAlmostEqual(medir(trayectoria(45))[2], 2.883, places=3)
        self.assertAlmostEqual(medir(trayectoria(90))[2], 4.077, places=3)

    def test_barrido(self):
        """Comprueba que los cambios de ángulo recorren los 91 grados en orden."""
        secuencia = list(dict.fromkeys(angulo_en(i) for i in range(14 * FPS, 38 * FPS)))
        self.assertEqual(secuencia, list(range(91)))

    def test_paleta(self):
        """Comprueba los colores de anclaje y la transición entre ellos."""
        for a, rgb in COLORES.items():
            self.assertEqual(color(a), rgb)
        self.assertGreater(color(45)[1], max(color(45)[::2]))
        self.assertGreater(color(90)[0], color(90)[1])

    def test_vertical(self):
        """Verifica x = 0 y comprueba píxeles de la vertical y de la cúpula."""
        self.assertTrue(all(x == 0 for _, x, _ in trayectoria(90)))
        imagen = fotograma(39 * FPS)
        self.assertEqual(imagen.getpixel((ORIGEN[0], 980)), color(90))
        self.assertNotEqual(imagen.crop((200, 900, 910, 1310)).tobytes(),
                            fotograma(12 * FPS).crop((200, 900, 910, 1310)).tobytes())

    def test_codigo(self):
        """Comprueba que cada línea cabe en el ancho del panel en píxeles."""
        self.assertLessEqual(max(fuente(21, "mono").getlength(linea) for linea in LINEAS), 830)
