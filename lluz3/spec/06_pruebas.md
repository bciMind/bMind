# Cómo ponerlo a prueba

> La hipótesis falla si conservar alternativas encarece el recorrido sin mejorar la recuperación de una lectura descartada, o si una paráfrasis cambia el original sin dejar rastro.

## Diseño de la comparación

Comparar tres recorridos sobre las mismas frases y las mismas fuentes. Primero un léxico, después el léxico con relaciones tipadas y, por último, ambos con candidatos de un modelo local. Fijar las versiones y el presupuesto de búsqueda. Presentar primero la frase incompleta y después una pista que confirme o contradiga la lectura más probable.

| Control | Qué registrar |
|---|---|
| Sentido y cobertura | Aciertos entre los tres primeros candidatos, errores al forzar una elección y casos que el vocabulario deja fuera. |
| Revisión y coste | Cuántas veces reaparece el sentido correcto tras la segunda pista. Registrar tiempo, memoria y nodos revisados. |
| Transporte | Igualdad byte a byte tras el cambio de representación. Verificar los intervalos cuando una tilde se codifica por separado. |
| Efectos | Cambios externos durante la interpretación y tras negar o caducar el permiso. El resultado exigido es cero. |

## Una muestra con historia

En un deslinde de Noia de 1412 aparecen las grafías marco y marquo. La misma entrada medieval recoge el marco como medida de metal [9]. Los ejemplos modernos distinguen esas lecturas del marco de una discusión. En inglés, frontier puede aludir a un territorio o a lo que aún queda por conocer [10].

El paquete contiene 12 ejemplos de práctica, 12 de evaluación y una serie adicional de contrastes. Las frases son sintéticas y las etiquetas provisionales. Para medir generalización habrá que incorporar ejemplos independientes, reservar familias enteras de expresiones y revisar los desacuerdos con hablantes de cada lengua.
