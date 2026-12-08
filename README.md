# Miguel, el proyectil

Se simula un lanzamiento desde el suelo con velocidad inicial de 20 m/s y aceleración gravitatoria de 9,81 m/s². Se calculan las posiciones de 0° a 90° en incrementos de un grado. El alcance se mide en el último punto del vuelo y la altura en el punto más alto de la curva muestreada.

En Magi se usa Python 3 con Pillow y NumPy, las fuentes DejaVu y FFmpeg con libx264. Se ejecuta `python3 -m unittest -v` para verificar el modelo y `python3 render.py` para generar el vídeo, la pista WAV y el archivo `video/mediciones.json`.

La pista instrumental se sintetiza en `render.py` a 120 pulsos por minuto. Se dedica la pista a [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).

## Referencia interna

avisualizephysics, reel de Instagram `DfE2haIIvi3`, 29 de octubre de 2026. Se verificó en pantalla el 7 de diciembre de 2026. Los detalles de la referencia y de la cola se registran en `SPEC.md`.
