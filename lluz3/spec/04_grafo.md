# Preguntarle al grafo

> «Abstracción» es una consulta pequeña que obliga a elegir el tipo de relación. Una palabra puede llevar a varios artículos y cada artículo puede sostener afirmaciones distintas.

## Tres recorridos

El léxico de WordNet y OMW reúne formas por sentido [2]. La página española de desambiguación enlaza con filosofía, informática, pintura y psicología [3]. Wikidata permite preguntar, entre otras cosas, qué entidad figura como faceta de la informática [4]. El vínculo entre dos páginas y la afirmación con una propiedad concreta responden a preguntas diferentes.

| Frase de prueba | Candidato y control |
|---|---|
| «Una pila oculta su implementación» | Q224055, abstracción informática. Buscar la relación con informática mediante P1269. |
| «Reconoce rasgos comunes» | Q673661, proceso de abstracción. Pedir ejemplos particulares antes de cerrar la lectura. |
| «Water abstraction from the river» | Extracción de agua [5]. Ambas entidades anteriores quedarían fuera. |

## Traducción parcial a MeTTa

La reescritura de metagrafos y la integración de MeTTa con modelos de lenguaje tienen antecedentes [6–8]. El ejemplo propone un átomo local con cuatro campos y una consulta por patrón. La revisión viaja con la respuesta.

```
(claim Q224055 P1269 Q21198 wd-2581820456)
!(match &self (claim $q P1269 Q21198 $source) ($q $source))
```

El resultado esperado en este conjunto es el par Q224055 y wd-2581820456. La declaración de esa revisión carecía de referencias adjuntas. Encontrar la declaración permite auditar el origen. Su fuerza como evidencia sigue pendiente de evaluación.
