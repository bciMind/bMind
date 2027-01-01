# xSynth 001 · Early / Late · 早晚

Dos hebras de luz se cruzan en cinco lóbulos. Las frecuencias primas añaden los pequeños pliegues del contorno. El cian y el cobre giran en sentidos opuestos al recorrer los hilos de cada familia.

## Reproducir la lámina

Python 3.9 o posterior, sin paquetes externos, red, fuentes ni GPU. Ejecuta desde un directorio con permiso de escritura.

```bash
python3 xSynth-001.zip
```

Si lo has descomprimido, ejecuta `python3 xsynth.py` en la carpeta del código. El ZIP contiene la receta y el generador. Calcula la imagen completa al ejecutarse. Los archivos de salida son `xSynth-001/weave.png` y `xSynth-001/manifest.json`. Si ya existen con el mismo contenido se conservan. Para elegir otro destino usa `--out otro-directorio`.

El programa comprueba tres SHA-256 contra el manifiesto incluido, correspondientes al código del generador, los píxeles RGB y el PNG. Si hay una discrepancia se detiene antes de escribir. Puedes comprobar el PNG por separado en Fedora.

```bash
sha256sum xSynth-001/weave.png
```

Resultado esperado

```text
474899197f5aedccf82dc78051778c8deff28024e09371ff151b963630a92730
```

## Experimento de control

Invierte el orden de los dos signos y deja todos los demás parámetros intactos. Después repite esa variante a partir de su propio manifiesto.

```bash
python3 xSynth-001.zip --text '晚早' --out inversa
python3 xSynth-001.zip --manifest inversa/manifest.json --out replica
cmp inversa/weave.png replica/weave.png
```

Para cambiar solo L, edita una copia del JSON y ejecuta con `--manifest copia.json --variant --out prueba-L`. La opción `--variant` recalcula los hashes. Omítela al verificar. El manifiesto guarda el texto en claro. Usa una entrada pública.

## Qué se ha conservado y qué se ha diseñado para esta pieza

Los apuntes de L1 registran el valor empírico L = 1.3699393432470717. El ensayo de modulación suma los senos y cosenos de los 25 primos menores de 100. Las notas de L2 dan los desfases −π−φ y −π−ε, con φ = (1+√5)/2 y ε = 1/(10φ). En la lámina utilizamos las medias centradas de esas ondas. Con la transformación antigua 2·(media−1), ambas señales quedarían desplazadas hacia valores no positivos.

Para esta versión se diseñaron el paso de texto a fase, la geometría polar, el uso de L como torsión y la mezcla de luz. El reloj inspira la elección de las dos letras. Su regla de codificación no interviene en el dibujo.

1. Lee de 1 a 25 bytes UTF-8 sin normalización. Para 早晚 son E6 97 A9 E6 99 9A. Repite los bytes en orden hasta asignar uno a cada primo. El byte b añade 2πb/256 radianes a su frecuencia.
2. Para cada ángulo t de la vuelta calcula U y V, medias de cosenos y senos con sus desfases. U modifica el radio y V modifica el ángulo.
3. Dibuja 74 hilos exteriores y 34 interiores por color, con 24 576 muestras por hilo. La geometría de cinco lóbulos está definida por el parámetro petals. La torsión total entre los extremos de una familia debida a L es de L radianes en la fase W.
4. Acumula luz sobre cuatro píxeles vecinos por muestra y aplica la curva de exposición del manifiesto. El PNG RGB de 2048 × 2048 usa bloques sin comprimir para evitar variaciones entre compresores.

El texto se repite cíclicamente, así que, por ejemplo, A y AA producen el mismo dibujo. La huella verifica la reproducción del archivo. La imagen no identifica de forma unívoca el texto.

Los coeficientes de la pieza y las ecuaciones están en el JSON. El redondeo exacto queda definido en xsynth.py.

## Luna · text variant

![xSynth · Luna](variants/Luna/weave.png)

Generated with the text `Luna`. The [manifest](variants/Luna/manifest.json) records the parameters and checksums.

## 777 · Sofi wakes

![xSynth 777 · first narrative paragraph](xSynth-777/weave.png)

This image uses the SHA-256 fingerprint of the first narrative paragraph in *777 – Past Perfect* as its xSynth seed. The paragraph, seed, parameters, and output checksum are included in [the variant package](xSynth-777/README.txt).
