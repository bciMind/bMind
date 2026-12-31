# LLuz3 · guía breve para desarrolladores

## Formatos

Todos los ficheros `seeds/*.jsonl` son UTF-8: un objeto JSON por línea, sin coma entre registros. Conserva los identificadores de fuente; no conviertas una nota o una conjetura en una afirmación del grafo.

| Archivo | Campos y variantes | Uso |
|---|---|---|
| `fuentes.jsonl` | `id`, `kind`, `title`, `url`, `rights_or_scope` | Catálogo de procedencia. `id` es la clave local que otros registros referencian. |
| `grafo.jsonl` | Campos comunes `kind`, `subject`, `predicate`, `object`, `source`; `wd_claim` añade `reference_count` | Afirmaciones Wikidata (`wd_claim`), enlaces a artículos (`wd_sitelink`) y enlaces editoriales (`wiki_link`). QIDs y propiedades Wikidata se guardan como texto, sin inferir su verdad. |
| `lexico.jsonl` | `kind=form`: `lang`, `lemma`, `plural`, `gender`, `pos`, `source`; `kind=sense_note`: `lang`, `form`, `local_sense`, `locator`, `period`, `source` | Formas y notas de acepción; las notas locales conservan su localizador y fuente. |
| `train.jsonl`, `eval.jsonl` | `id`, `lang`, `origin`, `text`, `span`, `span_nfc`, `codepoints`, `utf8`, `target` | Ejemplos anotados. `target` contiene `action` y `value`; las acciones actuales son `qid`, `outside_pair` y `abstain`. |
| `sondas.jsonl` | `id`, `input`, `source`, `type`, `probe`, `candidates`, `measured` | Hipótesis exploratorias. `measured: false` indica que no son resultados medidos. |

En `train` y `eval`, `codepoints` y `utf8` son intervalos de base cero y extremo final excluido (`[inicio, fin)`) sobre `text` original. El primero cuenta puntos de código Unicode; el segundo, bytes UTF-8. `span_nfc` registra la forma normalizada aparte: no recalcules los offsets sobre ella.

## Ejemplos

Una arista existente en `seeds/grafo.jsonl`:

```json
{"kind":"wd_claim","subject":"Q673661","predicate":"P279","object":"Q781413","reference_count":0,"source":"wd-Q673661"}
```

`source` resuelve a una entrada de `fuentes.jsonl`, que fija la revisión de Wikidata. `reference_count: 0` registra lo observado en esa revisión; no demuestra que la proposición sea falsa ni que otra fuente no la respalde.

El exportador la representa como un átomo tipado en `poc/graph_seed.metta`:

```metta
!(add-atom &self (wd_claim Q673661 P279 Q781413 "wd-Q673661"))
```

Consulta de ejemplo para otra arista incluida:

```metta
!(match &self (wd_claim $subject P1269 Q21198 $source) ($subject $source))
```

Una línea de ejemplo anotado conserva la frase original, el tramo y el destino:

```json
{"id":"train-01","lang":"gl","origin":"synthetic","text":"A abstracción permite recoñecer o que teñen en común tres árbores moi distintas.","span":"abstracción","span_nfc":"abstracción","codepoints":[2,13],"utf8":[2,14],"target":{"action":"qid","value":"Q673661"}}
```

## Ciclo de edición

1. Añade o corrige la procedencia en `fuentes.jsonl` y usa su `id` en cada registro dependiente.
2. Mantén una línea JSON válida por registro y los offsets calculados sobre el texto original.
3. Ejecuta desde `lluz3/`:

   ```bash
   python3 -m unittest discover -s tests -v
   python3 poc/export_graph_metta.py
   ```

4. Si tienes Hyperon instalado, ejecuta `metta-py poc/graph_seed.metta`. La exportación es reproducible desde el JSONL; no edites a mano el `.metta` generado.

Los perfiles `lex` y `gl` bajan ZIP de WordNet/OMW y volcados SQL comprimidos de Galipedia. Se guardan con `bmind_fetch.py --get --dest ...` en una carpeta de datos fuera del repositorio. La POC actual no carga esos corpus: el grafo consultado procede de `seeds/grafo.jsonl`.

## Frontera propuesta con OKC / Nereids

No añadas un SDK de OKC a esta POC. El primer puente puede ser un contrato de archivos y CLI: input original → DU3 estructural → salida con hash/recibo → consulta de enlaces del grafo por QID y `source`. Mantén DU3 como transformador reversible y el grafo como capa de relaciones y procedencia; no supongas que DU3 resuelve significado. Nereids o un LLM podrían consumir después la salida tipada, con las fuentes intactas.

Ese adaptador y su round-trip todavía no existen. Antes de conectarlo, documenta el comando/API real de DU3 en OKCompressor core y prueba que decodificar reproduce exactamente el input. La demo actual prueba solo las reglas locales MeTTa sobre la semilla.

## Edge / AGI experiment
Roadmap idea: benchmark a 1B Luna model on a Pi-class SoC for memory, latency, and task quality. Treat “AGI soon” as speculation until measured. The OKC bridge stays file/CLI based: DU3 input and exact-restore receipt, followed by graph lookup that retains QID and source IDs; no OKC SDK is needed.
