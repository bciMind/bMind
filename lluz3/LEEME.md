# bMind · Semillas L3

**31 de diciembre de 2026 · Cuaderno privado de trabajo**

Descomprime el ZIP en una carpeta de trabajo, fuera del repositorio. Abre una terminal en la carpeta `lluz3`. El material de `seeds/` se puede leer ya. Ninguna descarga se ejecuta al abrir el paquete. El POC MeTTa usa solo esa semilla local.

## Primera prueba en Fedora

Necesitas Python 3.9 o posterior y curl. Sin pip, credenciales ni modelos. Los cuatro comandos descargan dos diccionarios, muestran sus coincidencias y después bajan las cinco tablas de Galipedia. Cambia la carpeta de datos si lo prefieres.

```bash
D=/mnt/data_linux/IT/_datasets/lluz3
python3 bmind_fetch.py lex --get --dest "$D"
python3 inspeccion_lex.py "$D" abstracción abstração abstraction marco marquo
python3 bmind_fetch.py gl --get --dest "$D"
```

Para estimar todo antes de bajar datos usa `python3 bmind_fetch.py lex gl --dest "$D"`. El plan funciona sin red. Con `--urls` muestra las direcciones y los controles, consultando solo los metadatos cuando hacen falta. Con `--get` descarga sin extraer y vuelve a comprobar los ficheros ya presentes. Si se corta, repite el comando. Los parciales de datos grandes llevan el sufijo `.part`. Los JSON pequeños de Wikidata se solicitan enteros.

Si utilizas un disco externo, comprueba el punto de montaje exacto con `lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS`. Sustituye el ejemplo antes de continuar. El control de montaje evita escribir en el disco interno si falta el externo.

```bash
M="/run/media/$USER/MI_DISCO"
D="$M/bMind-data"
python3 bmind_fetch.py lex gl --mount "$M" --dest "$D" --get
```

## MeTTa POC y prueba de datos

Desde esta carpeta, valida las semillas sin red ni credenciales:

```bash
python3 -m unittest discover -s tests -v
python3 poc/export_graph_metta.py
```

Si `metta-py` está disponible, ejecuta `poc/run_metta.sh`. Para una instalación aislada de Hyperon, sigue `poc/README.md`. El POC consulta la relación Q224055–P1269–Q21198, muestra su revisión y recorre los enlaces de desambiguación. No decide una lectura ni ejecuta acciones externas.

## Descargas independientes

Los tamaños son decimales y corresponden al espacio de los ficheros descargados. Los índices, la importación SQL y los datos extraídos requieren espacio adicional. El descargador reserva otros 128 MiB. Los tamaños de Wikimedia cambian con la edición.

| Perfil | Contenido | Tamaño aproximado |
|---|---|---:|
| `lex` | Princeton WordNet 3.0 y OMW 1.4, empaquetados por NLTK | 37,41 MB |
| `gl` | Galipedia, cinco tablas | 137,98 MB |
| `galnet` | SLI Galnet 3.0.29, LMF gallego, Universidad de Vigo | 1,9 MB |
| `wd` | Dos entidades de Wikidata con revisión fija | reserva de 2 MB |
| `abstractopedia` | Catálogo de abstracciones, nodos y relaciones tipadas | 50,81 MB |
| `pt` | Wikipedia en portugués, cinco tablas | 967,10 MB |
| `es` | Wikipedia en castellano, cinco tablas | 1,17 GB |
| `en` | Wikipedia en inglés, cinco tablas | 11,80 GB |
| `dict-gl` / `dict-es` / `dict-en` | Wikcionarios completos de esas ediciones en XML de artículos | 16,74 MB / 89,71 MB / 1,70 GB |
| `text-gl` / `text-es` | XML de artículos de Wikipedia | 378,84 MB / 5,27 GB |

Cada perfil es opcional. Para ampliar por pasos después de `lex gl` se puede ejecutar una línea cada vez. Si el destino es externo, añade `--mount "$M"` a cada llamada.

```bash
python3 bmind_fetch.py wd --dest "$D" --get
python3 bmind_fetch.py galnet --dest "$D" --get
python3 bmind_fetch.py abstractopedia --dest "$D" --get
python3 bmind_fetch.py pt es --dest "$D" --get
```

La primera pareja suma 175,39 MB. Con las tres piezas de Abstractopedia suma 226,20 MB. La alternativa con Galipedia, Wikcionario español y Abstractopedia suma 278,50 MB. El [volcado completo de Wikidata](https://dumps.wikimedia.org/wikidatawiki/entities/) rondaba 104,83 GB solo en JSON bzip2. Queda fuera de los perfiles.

### Si solo quieres curl

Alternativa al primer paso de `lex`. Ejecútala en una carpeta de datos vacía. Para integrarla con el inspector, el directorio de los ZIP debe llamarse `lex` y el argumento del inspector debe ser su padre.

```bash
(
  set -eu
  mkdir -p "$D/lex"
  cd "$D/lex"
  base='https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/packages/corpora'
  curl -q -fL --retry 3 -C - -O "$base/wordnet.zip"
  curl -q -fL --retry 3 -C - -O "$base/omw-1.4.zip"
  sha256sum -c - <<'SUMS'
cbda5ea6eef7f36a97a43d4a75f85e07fccbb4f23657d27b4ccbc93e2646ab59  wordnet.zip
3b941e664852f3297b6040236626065796a2aaf7d7f9eec8779a3beaa1096c2d  omw-1.4.zip
SUMS
)
```

## Cómo leer las muestras

- `seeds/fuentes.jsonl` ofrece 11 referencias. `grafo.jsonl` contiene una selección manual de ocho declaraciones de Wikidata, siete enlaces entre entidades y artículos y cuatro enlaces de desambiguación de la Wikipedia en español. Las ocho declaraciones seleccionadas indicaban cero referencias en las revisiones citadas. Se conserva esa característica.
- `lexico.jsonl` contiene cuatro fichas de formas y seis apuntes por sentido. `gl` y `es` comparten «abstracción» y distinguen «abstraccións» de «abstracciones». La lengua de una entrada se registra aparte de la edición del diccionario donde se encontró. Las formas medievales tienen una marca de época y una localización bibliográfica.
- `train.jsonl` y `eval.jsonl` contienen 12 frases originales de prueba cada uno. Son ejemplos sintéticos para ensayar el formato y la separación de sentidos. Las etiquetas son propuestas para revisión humana. Los conjuntos son demasiado pequeños y próximos para demostrar generalización. Para evaluación ciega, oculta `target` al sistema y no uses `eval` como contexto, ajuste o índice de ejemplos.
- `target.action` admite `qid` para uno de los dos conceptos, `outside_pair` para un sentido fuera de la pareja y `abstain` cuando el contexto no decide. Las etiquetas locales distinguen linde, metal, marco físico, encuadre del debate, arte, extracción de agua y mes. El caso de *março* comprueba la cedilla.
- Los intervalos `codepoints` y `utf8` empiezan en cero y excluyen el extremo derecho. Se calculan sobre el original. `eval-02` usa una tilde combinante. La forma auxiliar NFC es útil para buscar, pero sustituir el original altera las posiciones.
- `sondas.jsonl` conserva cuatro operaciones inspiradas directamente en L3 y dos propuestas. Son candidatos sin distancias calculadas. Una analogía sugerente sigue abierta a contraejemplos.
- `inspeccion_lex.py` lee los ZIP de NLTK en memoria y cruza por identificador de synset de PWN 3.0. No escribe una base de datos. Una celda vacía indica falta de cobertura en esa tabla. Un synset compartido sugiere un sentido común que habrá que comprobar con la frase.

## Cómo se forma el grafo

Para cada wiki y fecha, `page.page_id = pagelinks.pl_from` identifica el origen. `pagelinks.pl_target_id = linktarget.lt_id` recupera el par de destino `(lt_namespace, lt_title)`. Búscalo en `page` por `(page_namespace, page_title)` con una unión externa para conservar enlaces rojos. Para artículos filtra el origen y el destino al espacio 0. Conserva el enlace original, resuelve los redireccionamientos aparte con detección de ciclos y registra las páginas de desambiguación. La propiedad `wikibase_item` en `page_props` asocia el identificador de página al QID cuando existe. No reutilices IDs locales entre lenguas.

Un enlace editorial apunta a otra página. Una declaración de Wikidata especifica una propiedad. Una acepción cuenta cómo se usa una palabra. Las tres relaciones se pueden recorrer juntas si cada arista conserva tipo y procedencia.

## Integridad y procedencia

Las tablas de una wiki se descargan con una misma fecha tomada del manifiesto SHA-1 de Wikimedia. Si cambia la edición, se crean nombres nuevos. Revisa la fecha de cada fuente antes de combinarlas. Para Galnet se comprueba el identificador del blob Git publicado. Las entidades de Wikidata se comprueban por QID y revisión. Para OMW, WordNet y Abstractopedia se incluyen tamaños y SHA-256 de los catálogos consultados. Si cambia un fichero y la comprobación falla, revisa la fuente antes de apartar el parcial o actualizar su suma esperada. Si el servidor rechaza la reanudación, mueve el parcial a otro nombre y repite desde cero.

Cada fichero verificado recibe un `.receipt.json` y un `.sha256`. Las descargas quedan en tu equipo. Para verificar de nuevo sin conexión puedes ejecutar `(cd "$D/lex" && sha256sum -c ./*.sha256)`.

Fuentes de descarga y documentación

- [Índice y sumas de NLTK](https://raw.githubusercontent.com/nltk/nltk_data/gh-pages/index.xml), [OMW y cobertura por lengua](https://omwn.org/omw1.html), [Galnet en LMF y RDF](https://github.com/xavier-gz/SLI_Galnet).
- [Galipedia](https://dumps.wikimedia.org/glwiki/latest/), [Wikipedia PT](https://dumps.wikimedia.org/ptwiki/latest/), [ES](https://dumps.wikimedia.org/eswiki/latest/), [EN](https://dumps.wikimedia.org/enwiki/latest/), [Wikcionario](https://dumps.wikimedia.org/eswiktionary/latest/), [entidades de Wikidata](https://www.wikidata.org/wiki/Wikidata:Data_access).
- Esquema de MediaWiki para [pagelinks](https://www.mediawiki.org/wiki/Manual:Pagelinks_table), [linktarget](https://www.mediawiki.org/wiki/Manual:Linktarget_table), [redirect](https://www.mediawiki.org/wiki/Manual:Redirect_table) y [page_props](https://www.mediawiki.org/wiki/Manual:Page_props_table).
- [Manifiesto de Abstractopedia](https://abstractopedia.org/downloads/downloads.manifest.json). El paquete contiene referencias y sumas. Los datos se descargan solo si eliges el perfil.

Conserva las licencias y atribuciones de cada recurso por separado. El lote de trabajo no incluye los corpus de terceros ni les asigna la licencia de bMind.
