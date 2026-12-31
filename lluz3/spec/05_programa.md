# Una propuesta recompilable

> El modelo de lenguaje propone expresiones. El compilador las convertiría en un programa funcional que se pueda inspeccionar, versionar y corregir antes de tocar otro sistema.

## Un cambio de una sola premisa

Supongamos que un modelo propone registrar un desplazamiento del límite. Aparece un testimonio nuevo que solo acredita el traslado del mojón. El dato que corrige es la clase de objeto observado. El plan anterior se invalida y se genera una segunda versión.

```
let m = span("e1", 11, 17)
let a = DOM(m, "territorio")
let b = alternatives(a, "linde", "mojon")
ask b
propose registrar("señal desplazada", b)
```

La función alternatives conserva los candidatos. La última línea representa una solicitud de escritura. El registro de prueba debe seguir intacto al analizar, traducir o mostrar el programa. Una propuesta puede contener una hipótesis pendiente de resolver.

| Etapa | Regla de transición |
|---|---|
| Compilar | Validar tipos y dependencias. Al cambiar una premisa, volver a generar los nodos afectados y mostrar la diferencia. |
| Aceptar | Una persona puede adoptar la propuesta como decisión. Sus afirmaciones conservan la evidencia y las dudas originales. |
| Autorizar | Comprobar sujeto, acción, recurso, versión, vigencia y alcance. Una versión nueva exige verificar la autorización de nuevo. |
| Ejecutar | Registrar entrada, acción, resultado y evidencia. Si no consta un resultado, la ejecución continúa sin confirmar. |

El grafo conceptual admite ciclos. En cada versión, el plan de ejecución ordena dependencias sin ciclos. Una repetición necesita un límite explícito. La generación de otra versión del programa conserva la anterior y su historial de decisiones.
