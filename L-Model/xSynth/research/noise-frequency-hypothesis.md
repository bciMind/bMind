# xSynth · nota de investigación sobre una coincidencia de ruido

Estado: hipótesis numérica exploratoria. No es resultado físico ni validación del L-Model.

## Pregunta

¿Tiene la raíz de fase \(\phi/\pi\) alguna relación con el nivel de ruido que se calcula en el filtro \(R_1C_1\) descrito en el artículo de sensores GMR?

## Hechos comprobados

La fórmula sinusoidal anotada en L-Model contiene el desfase \(\phi/\pi\), donde \(\phi=(1+\sqrt5)/2\). Su primera raíz positiva es

\[
\sigma_0=\frac{\phi}{\pi}=0.5150362148\ldots
\]

En la demo xSynth, el parámetro empírico es \(L=1.3699393432470717\ldots\). No aparece en la ecuación de ruido del artículo.

El artículo de Davidaș et al. (2025) analiza ruido de sensores magnetorresistivos. Para su filtro \(R_1C_1\), da \(R_1=10\,\mathrm{M\Omega}\), \(C_1=10\,\mu\mathrm F\), \(R_{ESR}=160\,\mathrm{m\Omega}\), y menciona una contribución de ruido de \(1.3\,\mathrm{nV}/\sqrt{\mathrm{Hz}}\) a \(0.5\,\mathrm{Hz}\).

Fuentes: https://pmc.ncbi.nlm.nih.gov/articles/PMC12527107/ · https://doi.org/10.3390/s25196182

## Cálculo reproducido

La frecuencia de corte calculada con los parámetros publicados es

\[
f_c=\frac{1}{2\pi R_1C_1}=0.0015915494\ldots\,\mathrm{Hz}.
\]

Usando \(T=300\,\mathrm K\), ruido térmico \(e_{nR}=\sqrt{4k_BTR_1}\), ruido ESR \(e_{nC}=\sqrt{4k_BT R_{ESR}}\), y la ecuación del filtro del artículo,

\[
e_{nf}(f)=\sqrt{\frac{(f/f_c)^2}{1+(f/f_c)^2}e_{nC}^2+\frac{e_{nR}^2}{1+(f/f_c)^2}},
\]

se obtiene aproximadamente:

| Frecuencia evaluada | Ruido calculado, convención de la fórmula |
|---:|---:|
| 0.500000 Hz | 1.296 nV/√Hz |
| \(\phi/\pi=0.515036\) Hz | 1.259 nV/√Hz |
| \(L\phi/\pi=0.705568\) Hz | 0.920 nV/√Hz |

La última cifra multiplicada por \(\sqrt2\) da \(1.3005\,\mathrm{nV}/\sqrt{\mathrm{Hz}}\). Es una cercanía llamativa con el 1.3 citado, pero depende de introducir dos decisiones nuevas: mapear frecuencia como \(f=L\phi/\pi\,\mathrm{Hz}\) y multiplicar la amplitud espectral por \(\sqrt2\).

## Interpretación y límites

- La raíz \(\phi/\pi\) es adimensional. Interpretarla como Hz requiere una escala física externa.
- \(L\) se usó como factor geométrico/torsión en xSynth. La regla \(f=L\phi/\pi\,\mathrm{Hz}\) se propone aquí como experimento, no se deriva de la definición original de \(L\).
- La fórmula publicada ya calcula densidad espectral de tensión. Aplicar \(\sqrt2\) solo sería válido si se especifica una conversión de convención (por ejemplo, unilateral/bilateral o pico/RMS) compatible con las definiciones y unidades del artículo. No se ha establecido que tal conversión corresponda aquí.
- Por tanto, el ajuste \(0.920\times\sqrt2\approx1.3005\) es una coincidencia numérica que pide comprobación. No prueba predicción, causalidad ni conexión física de L-Model con ruido GMR.
- Para avanzar, habría que verificar la convención espectral exacta del paper y de la cifra de 1.3, extraer la curva de Figure 6 o recalcularla desde sus parámetros completos, y fijar una regla de unidades antes de comparar.

## Registro corto

Observación: \(L\phi/\pi\approx0.705568\,\mathrm{Hz}\) y el filtro da cerca de \(0.920\,\mathrm{nV}/\sqrt{\mathrm{Hz}}\); al aplicar \(\sqrt2\) aparece \(1.3005\). Estado: pista para investigar, con el factor \(\sqrt2\) pendiente de justificación.
