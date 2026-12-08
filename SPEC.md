# SPEC — tiro-parabolico (Miguel, el proyectil: de 0° a 90°, grado a grado)

## Fuente (solo interna, NO en vídeo ni texto de publicación)
- avisualizephysics, IG reel `DfE2haIIvi3`, 2026-10-29.
  Verificado en pantalla 2026-12-07 22:10 (navegador, 19 min,
  varias vueltas con sonido): bucle de unos 19 s (reinicios
  cada 18,9 s); barrido de 0° a 90° en unos 16 s y luego unos
  3 s fijo en 90° antes de reiniciar de golpe a 0°.
  «Miguel» NO es una persona: es el nombre que el vídeo da
  al proyectil, una bola luminosa que dispara un pequeño
  cañón gris situado en el extremo izquierdo de una línea
  de suelo. El cañón gira con el ángulo θ. Cada lanzamiento
  dibuja una trayectoria parabólica y las anteriores quedan
  como líneas finas tenues, formando un abanico en forma de
  cúpula. En un mismo instante se ven varios puntos luminosos
  sobre la trayectoria vigente, como posiciones sucesivas del
  proyectil. Color por ángulo: azul (0–12°) → cian/verdoso
  (12–23°) → verde (máximo alcance ~45°) → violeta (45–58°)
  → violeta/rosa (58–79°) → rosa/magenta (79–90°). A 90°:
  línea rosa vertical en el borde izquierdo, puntos rosas,
  cúpula completa, altura máxima y alcance cero; sin texto
  de cierre ni créditos, reinicia de golpe. Textos en
  pantalla: «Projectile X Miguel», «@avisualizephysics»,
  «θ = X°» en grande (X de 0° a 90°, grado a grado), barra
  de progreso fina bajo θ, «PROJECTILE MOTION» y las
  fórmulas «x(t) = v₀cos(θ)t» y
  «y(t) = h₀ + v₀sin(θ)t − ½gt²», logotipo «AV» abajo a la
  derecha. No aparece ningún otro número: ni alcance, ni
  altura, ni velocidad inicial, ni h₀, ni g. Audio: pista
  musical rítmica con un cántico vocal repetido («Miguel,
  Miguel» según el pie); sin narración ni explicación.
  Pie: «Miguel has range. Until he reaches 90°. 😭🎯
  0° to 90°, one degree at a time. Stay for the final
  “Miguel, Miguel.” 🔊». Datos de la publicación vistos
  en la página: 29,5 mil «Me gusta», 1.006 comentarios,
  844 reposts, 15,6 mil compartidos (el conector de
  Instagram devolvió antes 14.683 «Me gusta» y 129
  comentarios; se toma la página en vivo como referencia).
  Aprobado por Francisco: «Agrégalo a cola» 2026-12-07
  21:50 y «Agenda» 2026-12-07 22:06.

## Qué se construye
Vídeo Reox Lab en Magi con Python: el proyectil Miguel,
lanzado por un cañón que sube el ángulo de tiro de 0° a 90°,
grado a grado, con el abanico de trayectorias en forma de
cúpula. Como el original no muestra ningún valor numérico,
los parámetros son decisión de diseño (se miden y se
publican los medidos, sin forzarlos): v₀ = 20 m/s,
h₀ = 0 m (cañón sobre la línea de suelo), g = 9,81 m/s².

- **Trayectorias**: x(t) = v₀·cos(θ)·t,
  y(t) = v₀·sin(θ)·t − ½·g·t², exactas. Alcance
  R(θ) = v₀²·sin(2θ)/g; altura máxima
  H(θ) = v₀²·sin²(θ)/(2g); tiempo de vuelo
  T(θ) = 2·v₀·sin(θ)/g. Valores de referencia (se verifican
  contra la simulación real, no se fuerzan):
  R(0°) = 0 m; R(15°) = 20,387 m; R(30°) = 35,312 m;
  R(45°) = 40,775 m (máximo); R(60°) = 35,312 m;
  R(75°) = 20,387 m; R(90°) = 0 m. H(45°) = 10,194 m;
  H(90°) = 20,387 m (máxima). T(45°) = 2,883 s;
  T(90°) = 4,077 s.
- **Cañón y suelo**: cañón gris en el extremo izquierdo
  de una línea de suelo horizontal, que gira con θ;
  proyectil como bola luminosa con varios puntos luminosos
  sobre la trayectoria vigente (posiciones sucesivas).
- **Abanico**: las 91 trayectorias (0° a 90°, una por
  grado) quedan como líneas finas tenues; al final se ve
  la cúpula completa. La trayectoria vigente es más gruesa
  y brillante.
- **Color por ángulo**: igual que el original, azul →
  cian → verde (45°) → violeta → rosa/magenta (90°).
- **HUD en vivo**: «θ = X°» en grande, alcance R(θ) y
  altura H(θ) en metros, fórmulas x(t) e y(t) en pantalla.
- **Final en 90°**: trayectoria vertical, alcance cero,
  altura máxima, cúpula completa; el chiste del original
  («Miguel has range. Until he reaches 90°») se cuenta
  con los números medidos, sin citar el pie original.
- Sin narración genérica. Audio propio CC0 1.0 documentado.
- Todo en español y unidades métricas.
- Sin leyenda de crédito al autor original en vídeo ni texto.
  La fuente queda solo en este SPEC y en el README interno.

## Vídeo
- 45,0 s, 1080×1920, 30 fps, H.264 + AAC.
- Sin panel de código al inicio: se abre con la simulación
  (gancho 0–3 s). El código aparece como fragmento breve a
  mitad del vídeo (1–6 líneas clave, fijas, con letra grande
  y zoom); el archivo completo (`tiro_parabolico.py`) queda en el repo
  y enlazado en la descripción.
- Logo v2 circuito dorado visible en la cabecera.
- «Simulado con Python» abajo.
- Tarjeta de suscripción solo al final («Ciencia y tecnología
  sin humo» + @reoxlab).
- Fases: 0–3 s gancho (barrido en movimiento + pregunta en
  pantalla); 3–10 s cañón, suelo y fórmulas; 10–20 s barrido
  0°→~45° (el cambio: el ángulo crece); 20–24 s fragmento
  breve de código (líneas clave de `tiro_parabolico.py`, fijas, con
  zoom); 24–38 s barrido hasta 90° con el abanico creciendo
  y el HUD en vivo; 38–42 s fotograma final en 90° con los
  medidos; 42–45 s resultados y tarjeta.

## Máquina y cola
- Magi, Python. **Construye Codex** (cuenta nueva
  gabbellence, Plus, sesión de rixuko en Magi; la cuenta
  vieja de reox sigue limitada hasta 2026-12-15 15:03).
- Lanzador: `~/workspace/tiro-parabolico-codex-launch.sh`
  (puerta: carga < 4, ningún `codex exec` ni agy, y vídeo
  anterior existente; espera máxima 6 h).
- Posición en cola Magi: 29.ª, detrás de
  pi-triangulo-pascal. El build espera el vídeo de
  `pi-triangulo-pascal`.
- Repos: Gitea privado `fpena/tiro-parabolico`, rama
  `dev`; GitHub público `reoxlab/tiro-parabolico`.
  Espejo tras verificar.

## Publicación
- **Sáb 20 mar 2027 19:00 CST**, cinco redes: Facebook,
  Instagram, Threads, YouTube y X.
- Programar FB/YT el sáb 20 feb 2027 19:00 y X el sáb
  20 feb 2027 19:15.
- Texto de publicación:
  `~/workspace/reoxlab/tiro-parabolico-texto-publicacion.md`
  (BORRADOR hasta medir).
- X: texto corto de 280 caracteres como máximo (el texto
  completo no cabe); publicar por navegador del dispositivo,
  la nube da 403.

## Tests (10)
1. Trayectorias parabólicas con x(t) = v₀·cos(θ)·t e
   y(t) = v₀·sin(θ)·t − ½·g·t², v₀ = 20 m/s, g = 9,81 m/s²,
   h₀ = 0 m (verificar contra las fórmulas).
2. Alcance R(θ) = v₀²·sin(2θ)/g: máximo 40,775 m a 45°
   (tolerancia 0,1 %); R(30°) = R(60°) = 35,312 m;
   R(0°) = R(90°) = 0 m.
3. Altura H(θ) = v₀²·sin²(θ)/(2g): H(90°) = 20,387 m
   (máxima); H(45°) = 10,194 m.
4. Barrido θ de 0° a 90° grado a grado; al final las 91
   trayectorias forman la cúpula completa.
5. Color por ángulo: azul → cian → verde a 45° →
   violeta → rosa/magenta a 90°.
6. A 90°: trayectoria vertical, alcance cero, altura
   máxima, cúpula completa visible en el fotograma final.
7. HUD en vivo: θ en grande, R y H en metros, fórmulas
   x(t) e y(t) en pantalla.
8. Cañón gris en el extremo izquierdo de la línea de
   suelo, girando con θ; puntos luminosos sobre la
   trayectoria vigente.
9. Vídeo 45,0 s, 1080×1920, 30 fps, con audio real; fragmento
   breve de código con las líneas clave, logo v2 y «Simulado
   con Python» visibles en fotogramas leídos.
10. Texto de publicación actualizado con los medidos, sin
    BORRADOR y sin leyenda de crédito.
