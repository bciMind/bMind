# POC · consulta MeTTa sobre la semilla del grafo

## Qué enseña

El demo carga 19 relaciones locales y ejecuta tres reglas: recuperar una afirmación `P1269` junto con su fuente, leer la revisión fijada por esa fuente y seguir los cuatro enlaces editoriales de la página de desambiguación. `run_metta.sh` oculta los `()` de carga y pone etiquetas a los resultados.

El ejemplo demuestra consulta y procedencia sobre la semilla. No clasifica texto con un LLM, no valida por sí solo las afirmaciones de Wikidata y todavía no llama a DU3 ni a Nereids.

## Ejecutarlo desde la raíz de bMind

```bash
python3 -m unittest discover -s lluz3/tests -v
./lluz3/poc/run_metta.sh
```

Necesitas `metta-py` en el `PATH`. En Fedora 43, Hyperon 0.2.10 se puede instalar en un entorno aislado con Python 3.12:

```bash
sudo dnf install -y python3.12
python3.12 -m venv /tmp/lluz3-metta312
source /tmp/lluz3-metta312/bin/activate
python -m pip install hyperon
```

Después de activar el entorno, vuelve a ejecutar `./lluz3/poc/run_metta.sh`. No hace falta instalar ninguna biblioteca de grafo o de OKC. Para ejecutar MeTTa sí hace falta el intérprete Hyperon.

La salida queda así, sin imprimir cada átomo de carga:

```text
LLuz3 · DEMO LOCAL DEL GRAFO
Regla 1 · Busca la afirmación P1269 y conserva el ID de fuente:
  [(Q224055 "wd-Q224055")]
Regla 2 · Resuelve la revisión fijada por esa fuente:
  [2581820456]
Regla 3 · Sigue los enlaces editoriales de la página de desambiguación:
  ["eswiki:Abstracción (filosofía)", "eswiki:Abstracción (informática)", "eswiki:Abstracción (pintura)", "eswiki:Abstracción (psicología)"]
```

## Archivos

- `graph_seed.metta` se genera desde `../seeds/grafo.jsonl` y `../seeds/fuentes.jsonl`; no edites a mano el generado.
- `export_graph_metta.py` compila esos JSONL a hechos tipados y tres consultas.
- `run_metta.sh` regenera el archivo, ejecuta Hyperon y presenta los resultados.

La conexión posible con OKC es un contrato de archivos/CLI: DU3 puede producir una representación estructural; LLuz3 puede consultar QIDs y enlaces de fuente con el grafo. Esa conexión aún requiere un adaptador real y una prueba de restauración exacta.
