# POC · consulta MeTTa sobre semilla de grafo

Demostración local, pequeña y de solo lectura. Importa los 19 registros de `../seeds/grafo.jsonl` en el espacio MeTTa del proceso y consulta una relación con la fuente que la respalda.

## Comprobar la semilla sin instalar nada

Desde la carpeta `lluz3/`:

```bash
python3 -m unittest discover -s tests -v
python3 poc/export_graph_metta.py
```

La prueba valida los 19 enlaces, sus referencias, los 10 registros léxicos y los intervalos de código Unicode/UTF-8 de las 24 frases. También comprueba que la pregunta ambigua «Movendo os marcos» queda etiquetada para abstenerse.

## Ejecutar las consultas MeTTa

El ejecutable `metta-py` no está instalado en la máquina usada para preparar este paquete. Hyperon publica el intérprete Python `hyperon` y su README indica `metta-py` para ejecutar archivos `.metta`.

En Fedora, para mantener la instalación aislada:

```bash
python3 -m venv .venv-metta
source .venv-metta/bin/activate
python3 -m pip install hyperon
python3 poc/export_graph_metta.py
metta-py poc/graph_seed.metta
```

El archivo genera hechos desde JSONL y ejecuta tres consultas: la propiedad P1269 de Q224055, la revisión de Wikidata asociada y los enlaces editoriales de la página de desambiguación. Una coincidencia muestra qué contiene la semilla; no prueba la verdad de la afirmación ni su suficiencia como evidencia.

No hay modelo de lenguaje, credenciales, scraping ni llamadas externas en el POC. El único cambio de estado es insertar hechos en el atomspace local, en memoria, durante la ejecución. El POC no recompila ni ejecuta programas fuera de esa consulta.

Implementación de referencia: [Hyperon Experimental](https://github.com/trueagi-io/hyperon-experimental), licencia MIT. La disponibilidad del intérprete y el nombre `metta-py` se documentan allí.
