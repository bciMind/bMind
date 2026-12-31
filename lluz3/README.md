# LLuz3 · laboratorio privado de lectura, grafo y compilación

Versión de trabajo 0.1 · 31 de diciembre de 2026

LLuz3 convierte notas L3 de bMind en un borrador de diseño, semillas pequeñas y una prueba local de consultas sobre un grafo. Empieza por `bMind_lectura.md`; después, lee `spec/01_piedra.md` a `spec/07_fuentes.md`. Los PDF de `out/` son borradores para revisión.

**Flujo:** entrada preservada → interpretación con fundamento → consulta tipada → propuesta revisable → permiso explícito → efecto con recibo.

## Ejecutar el POC

Desde la raíz del repositorio bMind, esta línea valida las semillas, regenera el archivo MeTTa y muestra las tres consultas con etiquetas legibles:

```bash
python3 -m unittest discover -s lluz3/tests -v && ./lluz3/poc/run_metta.sh
```

Activa antes un entorno con Hyperon si `metta-py` no está en el `PATH`. La consulta usa solo los 19 registros locales de `lluz3/seeds/grafo.jsonl`; no lee los corpus descargados. El guion imprime los resultados sin las líneas vacías que produce la carga de átomos. Más detalles en [`poc/README.md`](poc/README.md).

## Semillas y corpus

`seeds/` contiene 19 relaciones de grafo, 10 notas léxicas, 12 ejemplos de práctica, 12 de evaluación, 6 sondas y 11 referencias. Cada línea es un objeto JSON UTF-8 (JSONL); los campos y un ejemplo están en [`DEVELOPMENT.md`](DEVELOPMENT.md).

Los corpus se descargan aparte y permanecen fuera del repositorio. Para WordNet/OMW y las cinco tablas SQL de Galipedia:

```bash
python3 bmind_fetch.py lex gl --get --dest /mnt/data_linux/IT/_datasets/lluz3
```

En la descarga realizada el 31-12-2026, `lex` ocupó 37,41 MB y `gl` 137,98 MB. Se guardan comprimidos, con recibos y SHA-256 junto a cada fichero; el descargador no los extrae ni importa en una base SQL. Para otros perfiles y el destino en disco externo, consulta [`LEEME.md`](LEEME.md).

## Mapa

- `bMind_lectura.md`: lectura razonada de las notas L3.
- `spec/`: propuesta técnica, gramática y fuentes.
- `seeds/`: ejemplos y referencias pequeñas, revisables a mano.
- `poc/`: exportador de JSONL a MeTTa, lanzador con salida legible y consultas locales.
- `tests/`: seis comprobaciones sobre esquema, procedencia y offsets Unicode.
- `bmind_fetch.py` e `inspeccion_lex.py`: descarga opcional e inspección léxica.
- `out/`: borradores PDF en castellano e inglés.
- `posts/`: semillas editoriales, no publicaciones.

## Estado

Las seis pruebas de semillas pasaron y el intérprete MeTTa ejecutó las tres consultas en Hyperon 0.2.10 con Python 3.12. La conexión con DU3, Nereids o un LLM no está implementada; benchmark y decisiones de canon permanecen pendientes.
