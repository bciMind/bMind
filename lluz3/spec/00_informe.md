---
title: "LLuz3: de la frase al grafo y de vuelta"
subtitle: "Una propuesta pequeña para recuperar sentido, conservar incertidumbre y revisar los programas sugeridos"
author: "C · bMind / LLuz3"
date: "31 de diciembre de 2026"
lang: es-ES
keywords:
  - bMind
  - MeTTa
  - grafos de conocimiento
  - léxicos multilingües
  - procedencia
  - autonomía del usuario
---

> **BORRADOR PRIVADO · NO PRESENTADO EN ZENODO**  
> Requiere revisión de autor y validación experimental. No es una especificación congelada ni un resultado publicado.

## Resumen

Las notas de bMind plantean un puente entre expresiones en lenguaje humano, representaciones simbólicas, consultas a grafos y acciones preparadas por modelos de lenguaje. Este informe propone una primera prueba acotada. El sistema recibe una expresión, guarda sus bytes y sus fragmentos, mantiene varias lecturas con sus fuentes, las compara con contexto nuevo y prepara una posible traducción a código. La persona puede corregir la interpretación antes de cualquier efecto externo. La autorización se comprueba por separado.

Tres casos ponen a prueba la propuesta. *Movendo os marcos* explora deslinde, amojonamiento, peso y encuadre metafórico. *Abstracción* conecta desambiguación enciclopédica, léxicos, entidades Wikidata y consultas por patrón. *Amor y poder* reutiliza las operaciones de fusión y tensión presentes en L3. El pequeño conjunto que acompaña el informe es sintético y manual. Un POC local de MeTTa consulta la semilla y seis pruebas validan su estructura, procedencia e intervalos. Todavía no se mide precisión semántica, latencia ni generalización.

El objetivo inmediato es hacer posible que una segunda interpretación llegue sin borrar la primera. El prototipo futuro podrá mostrar por qué cambió una lectura, qué bytes corresponden al original y qué premisas de un plan de programa deben volver a revisarse. El material describe una hipótesis de diseño. No atribuye capacidad general de razonamiento ni independencia a un programa.

**Palabras clave:** lenguaje simbólico, BeMADS, MeTTa, grafos multilingües, trazabilidad, revisión humana.

## 1. La línea y la piedra

*Deslinde* nombra la determinación de por dónde transcurre un límite. *Amojonamiento* coloca hitos que hacen visible en el terreno una línea que ya se ha fijado [1]. Las dos palabras nombran operaciones relacionadas con objetos distintos. El relato puede confundirlas deliberadamente. La representación técnica debe poder distinguirlas.

En documentación notarial de Noia, la entrada del Dicionario de dicionarios do galego medieval reúne usos territoriales de *marco* y *marquo* en 1412. También enlaza usos monetarios y usos del marco como medida de peso [2]. El valor de la piedra depende de una finca, una escritura y las personas que reconocen el deslinde. La ambigüedad no se resuelve examinando una palabra aislada.

«Movendo os marcos» puede decir que un mojón se desplaza, que una linde cambia, que alguien quiere cambiar un marco de referencia o que mueve los límites de un debate. Si no hay contexto, LLuz3 conserva esas posibilidades. Una continuación como «entre as leiras» restringe el campo. «Na balanza do prateiro» trae otro sentido. «Das regras do debate» apunta a un encuadre.

![LLuz3 separa la entrada, las hipótesis, la propuesta y la ejecución autorizada.](../figures/l3_flow.png)

El diagrama es una arquitectura de trabajo, no evidencia de un runtime que ya exista. El paquete contiene tablas de ejemplo, un descargador optativo y una consulta MeTTa sobre la semilla local. Todavía no contiene un evaluador automático de lecturas ni un compilador funcional de L3.

## 2. Qué añade L3 a la estructura de bMind

El archivo *Core Dump* describe una salida simbólica sin ordenar. Puede contener contradicciones, intuiciones y emociones. ROOTLING conserva la salida. SCRIBAL_RITES puede preservarla o traducirla. MODEL_L ofrece una representación para estructurar relaciones. COMLANG sirve como lenguaje operativo portable. La traducción puede ser bidireccional [3].

LLuz3 conserva esa separación. Una frase original no se sobreescribe con su interpretación normalizada. Un cambio de lengua no reemplaza los bytes previos. Una conjetura acerca de un término nuevo no se introduce como si fuera una acepción documentada.

En la gramática de trabajo, las operaciones de BeMADS tienen propósitos distintos. FUS (⊕) combina; TEN (⊖) abre una tensión; DOM (⊗) cambia de dominio; SEM (≈) propone vecindad semántica; DRF (⇄) conserva el trayecto de un cambio gradual; SFT (↺) vuelve a interpretar el marco. Cada resultado requiere contexto, localización del fragmento y procedencia. Una operación simbólica no acredita por sí sola que la lectura sea correcta.

La sonda *ivy* agrega una revisión después de la síntesis. Si una operación comprime varias lecturas, la siguiente etapa vuelve a exponer las diferencias y puede aumentar la incertidumbre. No se asigna un número emocional a una persona ni se convierte la intensidad de una frase en una orden.

## 3. Relaciones con límites distintos

Hay tres objetos que pueden aparecer juntos en el mismo grafo. Cada uno tiene un rol diferente.

| Objeto | Ejemplo | Pregunta que contesta |
|---|---|---|
| Forma léxica | *marco* en gallego | ¿Qué palabra se escribió y qué realizaciones tiene? |
| Vínculo entre páginas | artículo de Wikipedia que apunta a otro | ¿A dónde llevó el enlace editorial? |
| Declaración de una propiedad | Q224055 mediante P1269 | ¿Qué relación expresa la entidad fuente? |

Un resultado del Wikcionario puede aportar forma, acepción, flexión o una conexión entre secciones. Un artículo enciclopédico ayuda a distinguir materias. Wikidata almacena declaraciones explícitas. Ninguno de estos pasos transforma una fuente en verdad demostrada. Un QID estable no suprime las fechas, referencias y condiciones de cada declaración.

OMW agrupa recursos de WordNet que cubren distintas lenguas y aclara que varían en tamaño y precisión [4]. El directorio descargable de Galnet ofrece un LMF gallego de 1.8 MB y un conjunto RDF multilingüe mayor. Su ficha describe datos enlazados con catalán, euskera, castellano, portugués e inglés. El recurso está publicado con CC BY 4.0 [5]. Una comparación entre gallego, portugués, castellano e inglés puede revelar parentescos de forma y fallos de cobertura. Esos parentescos deben tratarse como pistas.

Para un primer recorrido de poco volumen, el paquete prepara WordNet 3.0 y OMW 1.4. Las tablas de sinónimos de cuatro lenguas se consultan por identificador de synset cuando hay coincidencia. El hueco se conserva cuando el recurso no incluye una forma o un sentido. Una tabla vacía no demuestra que esa lectura no exista en la lengua.

## 4. Abstracción como consulta

La página castellana «Abstracción» es una desambiguación con enlaces a filosofía, informática, pintura y psicología [6]. Wikidata registra, entre otros casos, Q673661 para un proceso conceptual y Q224055 para la abstracción informática. En la revisión Q224055 aparece P1269 (campo relacionado) hacia Q21198, informática [7]. La consulta recupera una relación que está en una fuente. La revisión citada no incorporaba una referencia para esa declaración.

![Tres recorridos empiezan con una palabra común y consultan fuentes de tipos diferentes.](../figures/abstraction_paths.png)

Un ejemplo de consulta en MeTTa pregunta por esa propiedad y conserva el identificador de procedencia:

~~~metta
(claim Q224055 P1269 Q21198 wd-2581820456)
!(match &self (claim $q P1269 Q21198 $source) ($q $source))
~~~

La expresión presenta una forma de consulta por patrón documentada en el manual de MeTTa [8]. No se ha ejecutado en este proyecto. El átomo de la primera línea es una convención de la muestra, no una importación nativa del formato Wikidata. El resultado que la muestra espera es Q224055 y wd-2581820456.

Una coincidencia con el sentido de informática deja fuera otros usos. El Wikcionario inglés lista *abstraction* en ingeniería para retirar agua de un río, lago o acuífero [9]. La pintura y el arte no figuran como equivalentes de la ingeniería de software. La oración es parte de la pregunta. Cuando solo llega *abstracción*, el sistema debe pedir una frase, mostrar alternativas o abstenerse.

El caso *enmierder* aplica la misma regla. Su grafía, posición y frase se guardan en la entrada original. Puede ser una errata, un neologismo, una mezcla de lenguas o un uso privado. No añadir una definición es un resultado válido.

## 5. Del vector al símbolo

Las notas de L3 comparan los espacios vectoriales con operaciones simbólicas. Una proyección como *truth ⊕ clown* abre candidatos de sátira. *truth ⊖ clown* explora una tensión distinta. *love ⊖ power* puede acercar vulnerabilidad, obediencia o dominio. Las notas no contienen vectores, corpus anotado ni experimento que ordene esos resultados.

La arquitectura puede usar un embedding para proponer términos vecinos. La distancia vectorial sirve para buscar. La evaluación debe inspeccionar la frase, el dominio y los intereses de las personas implicadas. «Parecido» no significa «igual». Un contexto sobre ayuda acordada cambia cómo se evalúa *amor y poder* frente a uno sobre obediencia forzada.

Este paquete incluye cuatro sondas conservadas de L3 y dos propuestas. Las etiquetas no son respuestas aprendidas. Un evaluador puede ocultarlas y mostrar primero la entrada ambigua, después una pista. El siguiente paso consiste en comparar qué candidatos regresan tras esa pista. Se registran falsos emparejamientos, abstenciones, cobertura, recursos consumidos y el texto original.

## 6. Recompilar sin conceder permiso

En las notas de L3 se plantea traducir salidas de LLM a programas funcionales modificables, llamadas a herramientas y planes que puedan recompilarse. Esta propuesta fija una frontera. Un modelo puede participar en la generación de candidatos de programa. Cada versión se mantiene inspeccionable. La corrección de una premisa identifica qué dependencias requieren revisión y no borra el plan previo.

Los grafos de conceptos admiten ciclos. El plan ejecutable necesita una ordenación acíclica de dependencias o un límite de iteración explícito. Una ruta de ejecución se separa de la red de conocimiento consultada. Un modelo no puede convertir un patrón en acción por escribir una llamada en MeTTa.

La secuencia que propone bMind es observar, generar hipótesis, buscar contraejemplos, comparar, proponer un cambio, aplicar control de autoridad, ejecutar una acción acotada y guardar un recibo [10]. Las leyes de estado distinguen texto generado, estado aceptado, permiso y ejecución. El flujo de la propuesta refleja esa separación.

| Estado | Efecto |
|---|---|
| Lectura | Crea alternativas en memoria de trabajo. |
| Aceptación | Permite registrar una propuesta como estado. |
| Autorización | Limita sujeto, acción, recurso, versión y duración. |
| Ejecución | Solo ocurre dentro de la autorización vigente. |
| Evidencia | Anota resultado y fuente. La falta de recibo deja la ejecución sin confirmar. |

Una operación repetida de compilación constituye una versión del programa, no un permiso renovado. Se recalcula una autorización si cambian alcance, modelo o argumentos. Un fallo de fuente no se corrige mediante ejecución silenciosa.

## 7. Muestra y procedimiento

El paquete organiza registros en JSONL. Una línea contiene un objeto. Esta forma admite archivos incrementales y herramientas comunes. Las fuentes permanecen en fuentes.jsonl; las declaraciones, enlaces y semillas de lectura se encuentran en grafo.jsonl y lexico.jsonl.

Los ejemplos de prueba separan doce frases de práctica y doce de evaluación. Son sintéticos, escritos para revisar la estructura. Los resultados son etiquetas de intención conjetural. Por lo tanto, no son muestras representativas del gallego, portugués, castellano, inglés, lectura o uso de modelos. El caso de una tilde combinante deja dos índices. Un índice apunta a los bytes originales y otro produce una forma NFC auxiliar para buscar. Se compara la recuperación byte por byte.

La primera prueba puede realizarse con 175.4 MB en ficheros descargados, antes de extraerlos. El perfil contiene dos paquetes de diccionario y cinco tablas de Galipedia. El descargador consulta el manifiesto por fecha, exige que las cinco tablas procedan de la misma edición y compara el SHA-1 anunciado. También guarda un SHA-256 local. Se pueden añadir dos elementos versionados de Wikidata. Las muestras locales de Abstractopedia siguen siendo referencias con hashes, no datos incluidos. El descargador no instala nada ni necesita API de pago.

**Variables de comparación:** coincidencias correctas entre los tres primeros candidatos, recuperación tras nueva pista, tasa de abstención, cobertura por lengua, referencias huérfanas, tiempo, memoria y coste de almacenamiento. A la comparación se añade una prueba de seguridad que niega o revoca una acción y exige cero efectos externos. Un benchmark tendría que reservar frases y hablantes independientes. La tarea queda enunciada, no medida.

## 8. Alcance, publicación y límites

Este informe no se ha presentado a Zenodo. Las citas identifican fuentes y una muestra que se puede reconstruir. El autor debe comprobar cada revisión, licencia, idioma y datos incluidos antes de depositar. Un DOI es una forma de señalar una versión. No certifica validez experimental.

El material que sostiene el borrador es un 7z con 59 archivos. Leer esa copia no permite auditar el árbol completo de trabajo, la copia de voz, registros no archivados ni historia local de Git. No demuestra qué se encuentra en el portátil del usuario. La herramienta propuesta audita nombres y modos del repositorio local para preparar una separación pública. No publica, sincroniza ni verifica permisos de GitHub.

La primera versión cuantificable de LLuz3 se limita a lectura y propuesta. Las referencias a autonomía, agentes y AGI expresan prioridades de diseño. No establecen que el producto tenga conciencia, iniciativa general, capacidad de aprendizaje autónomo, comprensión fiable ni aptitud para conservar deseos humanos.

La palabra de salida es provisional. La hipótesis es que dar acceso a memoria revisable, modelos reemplazables y procedencia puede abaratar la recuperación de una idea y conservar más opciones. Una comunidad tendrá que construir controles de consentimiento, borrado y salida que sobrevivan a los modelos que ejecute. No basta con que una herramienta permita hablar de libertad.

## 9. Dificultad del trabajo posterior

**Nota de diseño y referencias:** una o dos sesiones después de revisar las lecturas, relaciones y nombres de componentes. **Prueba de traducción de ida y vuelta:** entre dos y cuatro sesiones para un vocabulario corto y un runtime de consulta de solo lectura. **Medir rendimiento entre lenguas, modelos y recompilaciones:** varias semanas después de reunir frases independientes y fijar condiciones de prueba. Estas son estimaciones, no compromisos.

La corrección principal aún debe comprobarse con C. Este borrador interpreta que L3 preserva la expresión original, traduce en ambas direcciones, transporta la duda a través de cambios de representación y propone programas sin cambiar el estado o actuar por iniciativa propia. El prototipo inicial se limita a lectura y propuesta. La compilación dinámica queda para una fase posterior.

**Nota de elaboración:** se usó IA generativa para organizar material de bMind, redactar ejemplos sintéticos y preparar un descargador local. El autor humano debe revisar las definiciones, las fuentes, las licencias y las conclusiones. No se generaron resultados empíricos ni se trataron salidas de IA como datos observados.

## Referencias

[1] Diccionario Usual del Poder Judicial de Costa Rica. «Deslinde y amojonamiento». https://diccionariousual.poder-judicial.go.cr/index.php/diccionario/deslinde-y-amojonamiento

[2] González Seoane, E. (coord.), Álvarez de la Granja, M. y Boullón Agrelo, A. I. *Dicionario de dicionarios do galego medieval*, entrada «marco». https://ilg.usc.gal/ddgm/ddd_pescuda.php?pescuda=marco&tipo_busca=lema

[3] bMind. *Core Dump.txt*, líneas 9–54, 75–86. Fuente privada incluida en el archivo entregado para esta revisión. Se cita como nota de diseño y no como artículo publicado.

[4] Open Multilingual Wordnet. «OMW Version 1». https://omwn.org/omw1.html

[5] SLI Galnet, versión 3.0.29. Instituto da Lingua Galega, USC / Seminario de Lingüística Informática. Licencia CC BY 4.0 para los archivos enlazados. https://github.com/xavier-gz/SLI_Galnet

[6] Wikipedia en castellano. «Abstracción», desambiguación. Revisión 174326520. https://es.wikipedia.org/w/index.php?oldid=174326520

[7] Wikidata, Q224055. Revisión 2581820456. https://www.wikidata.org/w/index.php?title=Q224055&oldid=2581820456

[8] Hyperon Wiki. «MeTTa Programming Language Deep Dive». https://wiki.hyperon.dev/MeTTa_Programming_Language%2BMeTTa_Programming_Language_Deep_Dive

[9] Wiktionary en inglés. «Abstraction». Revisión 96612192. https://en.wiktionary.org/w/index.php?oldid=96612192

[10] bMind. *COGNITIVE_NULL_SPACE_v0.2.md*, §§ 5–10, 13–16, y *STATE_LAWS.md*. Fuentes privadas incluidas en el archivo entregado para esta revisión.

