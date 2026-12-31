# LLuz3 · laboratorio privado de lectura, grafo y compilación

Versión de trabajo 0.1 · 31 de diciembre de 2026

LLuz3 convierte notas L3 de bMind en un borrador de diseño, semillas pequeñas y una prueba local de consultas sobre un grafo. Empieza por `bMind_lectura.md`; después, lee `spec/01_piedra.md` a `spec/07_fuentes.md`. Los PDF de `out/` son borradores para revisión.

**Flujo:** entrada preservada → interpretación con fundamento → consulta tipada → propuesta revisable → permiso explícito → efecto con recibo.

## Ejecutar el POC

Desde esta carpeta (`lluz3/`), esta línea valida los datos, regenera el archivo MeTTa y lo ejecuta si `metta-py` está disponible:

```bash
python3 -m unittest discover -s tests -v && python3 poc/export_graph_metta.py && if command -v metta-py >/dev/null 2>&1; then metta-py poc/graph_seed.metta; else echo 'Semillas validadas y MeTTa generado; falta metta-py para ejecutar las consultas.'; fi
```

La consulta usa solo los 19 registros locales de `seeds/grafo.jsonl`. No necesita ni lee los corpus descargados. El archivo y las tres consultas se describen en [`poc/README.md`](poc/README.md).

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
- `poc/`: exportador de JSONL a MeTTa y consultas locales.
- `tests/`: seis comprobaciones sobre esquema, procedencia y offsets Unicode.
- `bmind_fetch.py` e `inspeccion_lex.py`: descarga opcional e inspección léxica.
- `out/`: borradores PDF en castellano e inglés.
- `posts/`: semillas editoriales, no publicaciones.

## Estado

Las seis pruebas de las semillas pasaron en la preparación del paquete. El intérprete MeTTa y las consultas deben marcarse como ejecutados solo después de disponer de `metta-py` y correrlo. Benchmark, decisiones de canon y publicación permanecen pendientes.
