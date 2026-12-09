# TECNOLOGÍA E IMPACTO EN LA TRANSICIÓN ENERGÉTICA #

Tal como se comentó en las charlas relámpago, la pérdida de energías renovables por su no aprovechamiento en el momento es un tema vigente y de suma relevancia, especialmente considerando los impactos negativos que el avance de la sociedad y el desarrollo de la misma ha causado en el planeta. Hoy en día, lograr sacar el máximo provecho a las fuentes energéticas disponibles en el medio ambiente debe ser uno de los principales objetivos del desarrollo científico, tanto a nivel nacional como internacional. Esta idea se refuerza considerando que, de acuerdo con International Energy Agency (IEA), a pesar de proyectarse para 2030 un aumento en 2,6 veces respecto a 2022 en cuanto a capacidad acumulada de energía renovable (unos 9710 GW), aún estamos lejos de lograr la meta aceptada en el Acuerdo de París de triplicar la capacidad mundial de energía renovable para dicho año^{1}.

Contextualizando la problemática, una de las principales fuentes de energías renobables en la actualidad es la energía solar y puede ser utilizada de forma mucho más efectiva en la industria mediante las tecnologías de almacenamiento, particularmente en baterías de flujo redox o BESS ("Battery Energy Storage System")^{2}. Algunas de las características que representan la tecnología de almacenamiento en cuestión, las baterías de flujo redox han sido en los últimos años, son actualmente y deben ser a futuro sumamente relevantes en la transición energética. Según lo estudiado en la literatura, a continuación se destacan las principales propiedades que posee este sistema de retención de energía: resistencia a múltiples ciclos de carga y descarga (larga vida útil), mismo funcionamiento independiente de la ubicación geográfica (versatilidad y adaptabilidad), capacidad de desacoplar la potencia de la energía, entre otras^{3}. Estos factores permiten el uso y la aplicación de las baterías redox en diversos procesos con alto requerimiento energético. Eso sí, es importante destacar que existen distintos tipos de celdas de flujo redox, cada una con sus respectivas ventajas y desventajas. Por un lado, las batrías con vanadio en ambas semiceldas tienen aspectos positivos, como, por ejemplo, evitar las pérdidas irreversibles de lo almacenado causado por la contaminación de un electrodo por la especie del otro fieltro (ambos poseen el mismo elemento)^{3}. Además, relacionado con lo anterior, Yufit et al. y Khner et al. comentan también a favor de las celdas de vanadio con vanadio que evitar el ensuciamiento de la membrana, lo que es clave considerando que dicha situación conlleva la formación de dendritas metálicas^{3}, la pérdida de capacidad e incluso el desencadenamiento de reacciones secundarias en los electrolitos^{4}. 

No obstante, en este proyecto en concreto se consideraron las baterías con base de vanadio en un electrodo junto con hidrógeno en el otro (celdas de flujo redox hidrógeno-vanadio o HVRFB). Las de solo vanadio se descartan principalmente por por un motivo fundamental: para más de 10 de horas de uso, el costo del vanadio pasa a ser el 50% del costo total del sistema de almacenamiento, y cuando se llega a las 100 horas, solo el vanadio constituye el 90% del costo; el costo es una variable determinante en proyectos a largo plazo como todos los relacionados con la transición energética. Además, de acuerdo con Barros et al., la naturaleza de las celdas H2-V facilita el balance de electrolitos y permite sacarle el máximo provecho a la cinética más rápida de la reacción redox del hidrógeno^{5}; esto se logra gracias a que H2 (electrolito gaseoso) reemplaza un electrolito líquido (vanadio).

# BRECHA # 

La revisión bibliográfica consistió en revisar los modelos de celda de flujos estudiados en las diferentes dimensiones para entender cómo encaja la propuesta de un modelo pseudo 2D. En cuanto al modelo más simplificado, o sea, el 0D, en Shah et al. se asume que el catolito en la celda se encuentra en una situación de mezcla perfecta y que el canal no participa en el sistema^{6}. Luego, sobre el modelo base de este pryecto, es decir, el 1D, Pino-Muñoz et al. comenta que una de las limitaciones de la modelación es no considerar como parte de las reacciones la fracción del catolito que viaja por el canal^{7} (se incluye el canal a diferencia del 0D, pero aún con supuestos de simplificación). Además, al ser 1D asume también que la concentración es constante en el eje vertical, esto es, no hay consumo significativo del catolito en dicho tramo de la celda. Luego, en cuanto a lo estudiado por Li y König, ellos rompen el supuesto de concentración uniforme en el eje Y y modelan cómo varía la densidad de corriente producto del consumo del catolito, no obstante desprecian la presencia del canal al asumir que todo el catolito va por el electrodo correpsondiente^{8,9}. 


En base a esto, se elabora la brecha: "Los modelos de esta celda suponen que el electrolito es igual en la entrada y en la salida, no reportan qué parte del caudal atraviesa el electrodo y qué parte se va por el canal y/o no lo consideran directamente en el sistema". Como respuesta a la brecha identificada, se propone la construcción de un modelo pseudo 2D que se encarga de modelar el eje vertical de forma segmentada (Ny bloques en serie) y, al mismo tiempo, cuantificar qué fracción del catolito viaja por el canal y cuál por el electrodo. Esto se evalúa para un total de 2, 4, 8 y 16 divisiones comparadas respecto al caso base en que todo el eje se considera como un solo segmento (Ny=1); además, para la modelación se fija un mismo voltaje para todos los bloques en serie y se calcula en cada uno la concentración y la densidad de corriente. Junto con esto, para cada cantidad de segmentos considerada se estudia cómo impacta la variación del caudal, tanto en la densidad de corriente obtenida en la salida como en la fracción de catolito que atraviesa el canal. Como análisis complementario para una comparación más directa con el modelo de Barros et al., se plantea también un modelo que funciona de forma inversa, es decir, fija una corriente y busca por métodos numéricos el voltaje que permite dar esa corriente. De esta forma, según el voltaje obtenido para los distintos flujos y cantidad de segmentos considerados se evalúa qué tan fuerte en el supuesto de uniformidad de la concentración en el eje vertical; para esto se compara con el error considerado en el mismo modelo de referencia.

# MODIFICACIÓN # 

La modificación realizada al código base consiste básicamente en la inclusión de un lazo mediante un ciclo for con el que se realizan Ny iteraciones de las funciones definidas por Barros et al. La idea en la que se fundamenta esto es romper con el supuesto de la uniformidad de la concentración y densidad de corriente en el eje vertical de la celda, lo que se logra mediante la segmentación de dicho eje en N bloques. Cada bloque cuenta aporta su respectiva densidad de corriente, la que se define en función de la concentración del segmento corresponiente, que a su vez correpsonde a la concentración de salida del bloque anterior (aquel que está por debajo verticalmente hablando). De esta manera, se logra emular de manera simplificada lo que ocurre en la práctica y que no se modela en el modelo base 1D de referencia. Este procedimiento computacional es homólogo a pasar de asumir el sistema como un solo tanque con concentración uniforme, que es lo supuesto en Barros et al., a pasar a entender el sistema como un conjunto de tanques en serie, donde la alimentación del siguiente es la salida del anterior^{5}.

# RESULTADOS PRINCIPALES #

![descripción](figures/p02_fig3_desviacion.png)

Tal como se aprecia en la figura obtenida del código propuesto como modificación de la referencia, el número de segmentos considerado tiene un peso importante en la densidad de corriente final obtenida en la parte superior de la celda, es decir, en la salida del catolito del fieltro. El caso base, es decir, N = 1 entrega la menor densidad de corriente obtenible del modelo, es decir, el modelo 1D subestime la densidad de corriente generada por la celda de flujo redox H2-V. De esta manera, y tal como la figura lo muestra, aumentar la cantidad de segmentaciones del eje vertical del sistema entrega en la salida un mayor valor de densidad de corriente. Esto tiene que ver con que el modelo 1D utiliza directamente la menor concentración a la que llega el catolito y la asume como la única en el eje, sin embargo, al dividirlo en bloques, en cada uno de estos la concentración es superior a la mínima y cada una de estas está asociada a una densidad de corriente por encima de la mínima. El valor total se obtiene de la sumatoria de densidades de corriente de cada segmento, la cual es superior según más divisiones haya. 

Todo lo anterior es considerando un mismo caudal, pero también es interesante analizar los resultados de la diferencia entre el modelo base y el modificado entre caudales diferentes. Hay que partir diciendo que la magnitud de la diferencia entre ambos modelos se estimó comparando la densidad de corriente final obtenida con cada caudal respecto del de la densidad de corriente con la concentración mínima del modelo 1D. En función de esta medida, se estima que el modelo base subestima la densidad de corriente producida entre un 3,5 y 8,5%, para caudal alto y bajo respectivamente. Se utilizó en las simulaciones los caudales 22,5, 45 y 90 ml/min para estudiar el efecto del caudal en la variación de la concentración del catolito a lo largo del eje vertical. Tal como se ve en la figura, la máxima diferencia entre el modelo modificado y el base se obtiene con el caudal bajo 22,5%, debido principalmente a la conversión de catolito por pasada. Según uno de los supuestos de Barros et al., dado que se espera una baja conversión de la experimentación, se supone que el  tanque del cátodo está perfectamente mezclado y toma como uniforme la concentración (sin variación axial)^{5}. Esto se confirma con la modificación realizada, ya que, al aumentar el caudal desde 22,5 hasta 90 ml/min el porcentaje de diferencia respecto del 1D es cada vez menor. De esta manera, se concluye como resultado principal no solo que el modelo base subestima la densidad de corriente, sino también que esta subestimación va de la mano con la magnitud del caudal.

Otro resultado relevante que se obtuvo tiene que ver con la fracción de catolito que se va por el canal respecto a la que se va por el fieltro; lo cual se estableció como uno de los elementos de la brecha que justifican el proyecto en cuestión. Los resultados obtenidos del código indican que el aumento de la magnitud del caudal, además de producir una menor diferencia en la densidad de corriente obtenida respecto del modelo 1D, está asociado a una menor fracción del catolito que se va por el canal. Este fenómeno tiene que ver con el aumento diferido de las pérdidas de carga en los tramo del canal y del fieltro al ir creciendo el caudal, que sucede de manera más rápida en el canal por la presencia de codos^{5}. Este último elemento es clave, ya que, el código está configurado con 20 codos en sus parámetros y es este el motivo por el que se tiene este efecto de crecimiento más acelerado de la resistencia en el canal respecto del electrodo y es lo que provoca el paso por difusión del catolito hacia este último^{5}.

A continuación, se muestran las tablas con los resultados principales comentados previamente (construidas con la ayuda de IA, declarado más abajo):

**Tabla 1.** Corriente total de la celda (descarga, se muestra |I|) a voltaje fijo de 1,05 V, SOC de entrada 0,5 y 32 °C. Ny = 1 corresponde al modelo base.

| Q [ml/min] | φ [–] | \|I\| Ny = 1 (base) [A] | Ny = 2 [A] | Ny = 4 [A] | Ny = 8 [A] | Ny = 16 [A] | Desviación Ny = 16 vs. base [%] | Conversión de V(V) por pasada, Ny = 16 [%] |
|---|---|---|---|---|---|---|---|---|
| 22,5 | 0,153 | 2,671 | 2,763 | 2,828 | 2,872 | 2,898 | +8,49 | 16,0 |
| 45   | 0,146 | 2,854 | 2,923 | 2,969 | 2,998 | 3,014 | +5,58 | 8,3 |
| 90   | 0,135 | 2,974 | 3,021 | 3,051 | 3,068 | 3,077 | +3,45 | 4,3 |

Por otra parte, en la Charla Relámpago 2 se propusieron tres barreras que quedaban por ser planteadas y resueltas computacionalmente. Por temas de tiempo, de las tres se abordó únicamente la primera, es decir, evaluar el modelo barriendo distintos voltajes a corriente fija (el modelo modificado base fija un voltaje y calcula densidades de corriente, tal como se comentó previamente). La explicación del código se comenta más a detalle en el archivo del modelo, así que, en cuanto a los resultados más relevantes obtenidos de esta implementación adicional se tiene la siguiente tabla:

**Tabla 2.** Voltaje de celda a la misma corriente (descarga), con SOC de entrada 0,5 y 32 °C. La corriente objetivo es la del modelo base (Ny = 1) a 1,05 V. ΔV = V_pseudo-2D − V_1D.

| Q [ml/min] | \|I\| objetivo [A] | V modelo base [V] | V pseudo-2D, Ny = 16 [V] | ΔV Ny = 8 [mV] | ΔV Ny = 16 [mV] | ΔV/V Ny = 16 [%] |
|---|---|---|---|---|---|---|
| 22,5 | 2,671 | 1,0500 | 1,0569 | 6,17 | 6,92 | 0,66 |
| 45   | 2,854 | 1,0500 | 1,0547 | 4,26 | 4,71 | 0,45 |
| 90   | 2,974 | 1,0500 | 1,0530 | 2,74 | 3,00 | 0,29 |

Tal como se aprecia en la tabla, se tomó como referencia fija la corriente del modelo de referencia 1D, se utiliza un método numérico para buscar a qué voltaje la celda entrega justamente la corriente definida y se compara el voltaje calculado, tanto para Ny=8 como para Ny=16, con el voltaje correspondiente al modelo 1D (Ny=1). Considerando P=V*I, en los tres caudales estudiados y para los dos Ny considerados se obtiene un voltaje superior al base, es decir, el modelo 1D subestima tanto el voltaje como la potencia generada en la celda de flujo. En cuanto a la comparación con el error mínimo de Barros et al., este es de unos 6,6 mV y marca un punto límite: cualquier error por debajo indica que es correcto el supuesto de distribución uniforme en el eje vertical, mientras que al estar por encima se vuelve relevante la segmentación para evitar subestimaciones por culpa de los supuestos. Como lo muestra la tabla, a caudales altos es válido asumir uniformidad, lo que a su vez es coherente con lo que se presentó en la modificación principal a voltaje fijo en que se mostró cómo un caudal más alto se asemeja más a Ny=1. No obstante, a caudales bajos diferencia de potencial comienza a crecer y a Ny=16 supera el error mínimo, lo que da a entender que pierde efectividad tomar la concentración como constante y se vuelve relevante considerar la segmentación vertical.

# REPRODUCIBILIDAD #

De acuerdo con la rúbrica subida, el uso de IA para la redacción de las instrucciones de ejecución está autorizado, así que a continuación se presenta el paso a paso para la reproducción del código elaborado con Claude Opus 5.5 (Claude Code):

### Requisitos

- Python 3.12 (probado con numpy 2.5, scipy 1.18, matplotlib 3.11 y solve_dae).
- Dependencias en [requirements.txt](requirements.txt).

### Instalación

Desde la raíz del repositorio:

```bash
conda create -n rfb python=3.12 -y
conda activate rfb
pip install -e .
pip install -r requirements.txt
```

`pip install -e .` instala el paquete `rfbmodel1D` (modelo base) en modo editable.

### Ejecución

Todos los comandos se ejecutan desde la raíz del repositorio, con el entorno `rfb` activo y en este orden:

| Paso | Qué hace | Comando | Tiempo aprox. | Genera |
|---|---|---|---|---|
| 1. Caso de referencia | Corre un segmento con el modelo 1D original y lo compara con la referencia de la guía (i = −1141,8 A/m² a 45 ml/min) | `python tutoriales/P02_inicio.py` | 20 s | Resultado en pantalla |
| 2. Caso base y caso nuevo | Corre el modelo pseudo-2D con Ny = 1 (equivalente al modelo base) y Ny = 2, 4, 8 y 16 segmentos, a 22,5, 45 y 90 ml/min | `python src/pseudo2d.py --Ny 1 2 4 8 16` | 30 min | `resultados/p02_resultados.json` |
| 3. Verificación | Ejecuta 5 pruebas: caso de referencia, balance de Faraday, convergencia en Ny, estado cuasi-estacionario y caudal alto | `python src/verificacion_p02.py` | 3 min | `resultados/p02_verificacion.md` |
| 4. Figuras y tablas | Lee los resultados del paso 2 (no simula) y genera las Fig. 1 a 3 y la Tabla 1 | `python src/figuras_p02.py` | 5 s | `figures/p02_fig1*` a `p02_fig3*` (`.png` y `.pdf`), `resultados/p02_tabla1.md` y `.csv`, `resultados/p02_segmentos.csv` |
| 5. Operación a corriente fija | Para cada caudal, busca el voltaje al que el modelo pseudo-2D (Ny = 8 y 16) entrega la misma corriente que el modelo 1D a 1,05 V, y calcula la diferencia de voltaje ΔV = V_pseudo-2D − V_1D | `python src/corriente_fija.py` | 1 h 15 min | `resultados/p02_corriente_fija.json` y `.md`, `figures/p02_fig4_corriente_fija.png` y `.pdf` |

Tiempo total aproximado: 1 h 50 min.

Condiciones de operación de todos los casos: SOC de entrada 0,5 y 32 °C. Los pasos 1 a 4 usan un voltaje de celda fijo de 1,05 V. En el paso 5 se fija la corriente y el voltaje es el resultado.

### Figuras

| Figura | Contenido | Archivo |
|---|---|---|
| Fig. 1 | Corriente local i(y) y concentración de V(V) a lo largo del canal (Ny = 16, tres caudales) | [figures/p02_fig1_perfiles.png](figures/p02_fig1_perfiles.png) |
| Fig. 2 | Corriente total vs. número de segmentos (convergencia en Ny) | [figures/p02_fig2_convergencia.png](figures/p02_fig2_convergencia.png) |
| Fig. 3 | Desviación del modelo pseudo-2D respecto del caso base vs. caudal | [figures/p02_fig3_desviacion.png](figures/p02_fig3_desviacion.png) |
| Fig. 4 | Diferencia de voltaje entre el modelo pseudo-2D y el 1D a la misma corriente vs. caudal (Ny = 8 y 16), comparada con el error de validación del modelo base | [figures/p02_fig4_corriente_fija.png](figures/p02_fig4_corriente_fija.png) |

Para generar la Fig. 1 con otro número de segmentos: `python src/figuras_p02.py --Ny_fig1 8`.

### Notas

- Los pasos 3, 4 y 5 leen el archivo que genera el paso 2, así que hay que ejecutar el paso 2 primero. El paso 5 necesita en ese archivo los casos con Ny = 1, 8 y 16.
- Sin argumentos, `python src/pseudo2d.py` corre Ny = 1, 2, 4 y 8, como indica la guía del proyecto. Para incluir Ny = 16, como en los resultados presentados, hay que indicarlo con `--Ny`.
- El caso base corresponde a Ny = 1: con un solo segmento, el modelo pseudo-2D es igual al modelo 1D original.
- Los resultados se guardan caso por caso, y en el paso 5 cada evaluación de voltaje. Si la ejecución se interrumpe, lo ya calculado queda en el archivo y se reutiliza al relanzar el comando.
- Para correr un caso puntual: `python src/pseudo2d.py --Ny 8 --Q 45`. Opciones: `--V` (voltaje de celda [V]) y `--t_final` (tiempo de simulación por segmento [s], por defecto 200).
- En el paso 5, la búsqueda del voltaje usa `brentq` (SciPy) con tolerancia de 0,01 mV. Cada evaluación es una corrida completa del modelo y se requieren entre 3 y 5 por caso.
- Para correr un subconjunto del paso 5: `python src/corriente_fija.py --Ny 8 --Q 45`. Para rehacer solo su tabla y la Fig. 4 sin simular (unos segundos): `python src/corriente_fija.py --solo_tabla`.
- Al inicio pueden aparecer avisos `RuntimeWarning: invalid value encountered in scalar power`. Vienen del cálculo de condiciones iniciales del modelo base y no afectan los resultados.

# VERIFICACIÓN #

La verificación de los resultados obtenidos se realiza mediante el cálculo del error de Faraday, es decir, una medida comparativa de la concentración del vanadadio V o V(V) por dos formas diferentes que deberían coincidir en los casos de máxima idealidad: mediante el balance de materia y por la Ley de Faraday. Por un lado, en cuanto al balance de materia, este se refiere precisamente a calcular la diferencia de lo que entra y lo que sale de cada uno de los N segmentos considerados; eso sí, para poder compararlo con la Ley de Faraday se usa la diferencia de concentraciones para el cálculo del flujo que pasa por el segmento. Se calcula con: ṅ_flujo = Q · (c_V5,in − c_V5,mezcla). Por el otro lado, la Ley de Faraday calcula la cantidad de vanadio V que debe reducirse para lograr la densidad de corriente de salida de cada segmento; se calcula con ṅ_Faraday = −i · A_seg / F, considerando un electrón para la reducción del vanadio V a vanadio IV. De esta manera, la gracia del cálculo del error de Faraday es comprobar la consistencia del código en términos de la conservación de masa y carga a lo largo de los segmentos añadidos al modelo 1D de referencia. Tal como se presentó en la Charla Relámpago 2 el error de Faraday obtenido del modelo modificado es menor al 1%, concretamente 0,067%. 

# CONCLUSIONES #

En conclusión, la modificación realizada al código base de Barros et al. entrega información relevante sobre el funcionamiento de la celda de flujo redox H2-V: el modelo 1D subestima la corriente total generada respecto al modelo pseudo 2D con Ny segmentos verticales en serie. Tal como se vio en la sección de resultados principales, para Ny=16 segmentos la subestimación oscila entre 3,5 y 8,5% dependiendo del caudal considerado, es decir, también se mostró la influencia de la cantidad de catolito circulando el sistema por unidad de tiempo. Según los resultados obtenidos, y lo esperado según la  literatura, la conversión de catolito es mayor a caudales bajos y tiene más impacto en la corriente total generada por la celda de flujo al diferenciarse en mayor medida del modelo base 1D (Ny=1). De las barreras propuestas en la Charla Relámpago 2 se estudió la primera de ellas, es decir, el comprotameinto de la celda a corriente fija para lograr una comparación más directa con Barros et al. al usar el mismo criterio en función del RMSE de 6,6 mV. De esto se obtuvo que con Ny=16 segmentos y caudal bajo el supuesto de concentración uniforme en el eje axial se vuelve insostenible (llegando a una diferencia de potencial de 6,9 mV), a diferencia de lo que sucede a caudales altos en que el comprotamiento del sistema se asemeja más al 1D por la menor conversión del catolito (diferencias de potencial inferiores a 6 mV). Como próximos pasos a desarrollar en el futuro sobre este modelo pseudo 2D quedaría la evaluación de distintos estados de carga según el consumo del catolito, así como también evaluar desde qué tamaño de celda la potencia de bombeo se vuelve un parámetro relevante para la definición de un caudal óptimo de operación.  

# REFERENCIAS BIBLIOGRÁFICAS #

(1) International Energy Agency (IEA). Renewable Electricity. In Renewables 2026; IEA: París, 2026. https://www.iea.org/reports/renewables-2026/renewable-electricity (consultado el 6 de diciembre de 2026).

(2) Enel Chile. Almacenamiento de energía renovable en baterías (BESS). Enel Chile. https://www.enel.cl/es/conoce-enel/energia-renovable/bess-almacenamiento-de-energia.html (consultado el 5 de diciembre de 2026).

(3) Yufit, V.; Hale, B.; Matian, M.; Mazur, P.; Brandon, N. P. Development of a Regenerative Hydrogen-Vanadium Fuel Cell for Energy Storage Applications. J. Electrochem. Soc. 2013, 160 (6), A856–A861. https://doi.org/10.1149/2.086306jes

(4) Knehr, K. W.; Agar, E.; Dennison, C. R.; Kalidindi, A. R.; Kumbur, E. C. A Transient Vanadium Flow Battery Model Incorporating Vanadium Crossover and Water Transport through the Membrane. J. Electrochem. Soc. 2012, 159 (9), A1446–A1459. https://doi.org/10.1149/2.017209jes

(5) Barros, J.; Huerta, F.; Pino-Muñoz, C. A. Dynamic Water Transport and the Impact of Membrane Structural Changes in H₂-X Flow Batteries. Manuscrito enviado para publicación, 2026.

(6) Shah, A. A.; Tangirala, R.; Singh, R.; Wills, R. G. A.; Walsh, F. C. A Dynamic Unit Cell Model for the All-Vanadium Flow Battery. J. Electrochem. Soc. 2011, 158 (6), A671. https://doi.org/10.1149/1.3561426

(7) Muñoz, C. A. P.; Dewage, H. H.; Yufit, V.; Brandon, N. P. A Unit Cell Model of a Regenerative Hydrogen-Vanadium Fuel Cell. J. Electrochem. Soc. 2017, 164 (14), F1717–F1732. https://doi.org/10.1149/2.1431714jes

(8) Li, Y.; Skyllas-Kazacos, M.; Bao, J. A Dynamic Plug Flow Reactor Model for a Vanadium Redox Flow Battery Cell. J. Power Sources 2016, 311, 57–67. https://doi.org/10.1016/j.jpowsour.2016.02.018

(9) König, S.; Suriyah, M. R.; Leibfried, T. A Plug Flow Reactor Model of a Vanadium Redox Flow Battery Considering the Conductive Current Collectors. J. Power Sources 2017, 360, 221–231. https://doi.org/10.1016/j.jpowsour.2017.05.085

# DECLARACIÓN DE IA #

**Nombre:** Germán Rifo · **Proyecto:** P02 · **Fecha:** 09-12-2026

- [ ] No usé IA en este proyecto.
- [x] Usé IA para escribir, depurar o modificar el código.
- [x] Usé IA para documentar el código (comentarios, docstrings, instrucciones de ejecución).
- [x] Usé IA para elaborar o mejorar figuras o el esquema físico.
- [ ] Usé IA para mejorar la estructura o la redacción del texto.
- [x] Otro uso (detalle abajo).

| Herramienta (nombre y versión) | Para qué se usó | Archivos o secciones afectadas | Cómo verifiqué el resultado |
|---|---|---|---|
| Claude Opus 5.5 | Revisión bibliográfica: búsqueda de papers con información útil para el proyecto | [src/pseudo2d.py](src/pseudo2d.py), [src/verificacion_p02.py](src/verificacion_p02.py), [src/figuras_p02.py](src/figuras_p02.py) | La mayor parte de la revisión bibliográfica fue expuesta durante las charlas relámpagos, así que la verificación de lo revisado se obtuvo directamente en las presentaciones y en el feedback correspondiente. También, cada documento recomendado por Claude lo busqué en internet, lo descargué y se lo compartí para que lo revisara directamente y confirmara si era realmente útil para lo que estaba buscando en el momento |
| Claude Opus 5.5 (Anthropic), en Claude Code | Escribir y documentar el código del modelo pseudo-2D, la verificación, las figuras y los resultados | [src/pseudo2d.py](src/pseudo2d.py), [src/verificacion_p02.py](src/verificacion_p02.py), [src/figuras_p02.py](src/figuras_p02.py),[resultados/p02_resultados.json](resultados/p02_resultados.json), [resultados/p02_tabla1.md](resultados/p02_tabla1.md), [resultados/p02_tabla1.csv](resultados/p02_tabla1.csv), [resultados/p02_segmentos.csv](resultados/p02_segmentos.csv), [resultados/p02_verificacion.md](resultados/p02_verificacion.md), [src/esquema_fisico.py](src/esquema_fisico.py) | En la reunión con el ayudante encargado de mi proyecto le mostré los gráficos obtenidos y la idea general de cómo funcionaba la modificación realizada y llegó a la conclusión de que lo obtenido estaba bien. También con Claude directamente le pedí que revisara en más de una ocasión lo escrito y además de concluir que el código estaba bien, contrastó también con el error de Faraday para evaluar también no solo que el código en sí fuera coherente si no que tuviera sentido físico |
| Claude Opus 5.5 (Anthropic), en Claude Code | Realizar figuras en función del código escrito, tanto en PNG como en PDF | [figures/p02_fig1_perfiles.png](figures/p02_fig1_perfiles.png), [figures/p02_fig2_convergencia.png](figures/p02_fig2_convergencia.png), [figures/p02_fig3_desviacion.png](figures/p02_fig3_desviacion.png), | Tal como lo anterior, se preguntó a Claude dudas respecto a los resultados y para resolverlas volvió a correr la simulación para confirmar lo obtenido. Estas imágenes también se mostraron al ayudante para confirmar la dirección que se estaba tomando con el proyecto |
| Claude Opus 5.5 (Anthropic), en Claude Code | Resolución computacional de una de las limitaciones expuesta en la Charla Relámpago 2 (operación a corriente fija para la comparación con el error del modelo de referencia) | [src/corriente_fija.py](src/corriente_fija.py), [resultados/p02_corriente_fija.md](resultados/p02_corriente_fija.md), [figures/p02_fig4_corriente_fija.png](figures/p02_fig4_corriente_fija.png) | Los resultados obtenidos de la simulación adicional implementada según las propuestas realizadas en la Charla Relámpago 2 se contrastaron con el error del modelo de referencia y son coherentes con lo que se esperaba obtener. Además, físicamente tiene sentido al presentar un error de Faraday menor a 1% |
| Claude Opus 5.5 (Anthropic), en Claude Code | Elaboración de tablas en el formato de texto correcto para su escritura en este archivo README.md | Este archivo en la sección de resultados principales | Se verificó con los resultados obtenidos en los otros archivos para confirmar si los valores coincidían |
| Claude Opus 5.5 (Anthropic), en Claude Code | Elaboración y mejora del esquema física para el cumplimiento de los requsitos indicados en la rúbrica de la entrega | [img/esquema_fisico.png](img/esquema_fisico.png), [src/esquema_fisico.py](src/esquema_fisico.py), [modelo.md](modelo.md) | Se corroboró el contenido del esquema con la teoría detrás del modelo matemático, es decir, consistencia con el modelo físico de la celda según el modelo pseudo 2D. Se comprobó que se representaran los bloques en serie, con transporte de catolito por el fieltro y el canal, que se mostrara la densidad de corriente generada por cada bloque y fuera disminuyendo hacia arriba por el consumo del catolito. Se comprobó con la teoría de los papers, particularmente con el esquema y las reacciones de carga y descarga de Pino-Muñoz et al., de hecho se cuestionó el sentido de las flechas puesto por la IA, pero me aclaró la confusión y lo arregló^{7} |
| Claude Opus 5.5 (Anthropic), en Claude Code | Solicitud y aclaración de los supuestos utilizados para la definición del sistema físico y la elaboración del código del proyecto. La información entregada por la IA se utilizó para redactar la sección de supuestos en la sección de modelo físico en [modelo.md](modelo.md), tanto los utilizados directamente de Barros et al. como los propuestos por Claude en la confección del modelo. | [modelo.md](modelo.md) | Se corroboró con la referencia principal, es decir, con los supuestos utilizados por Barros et al. para confirmar que el sistema base era el mismo con las adiciones correspondientes a la modificación realizada en la que sustenta el proecto. También se comprobó que la lista de supuestos de Barros et al. coincidiera con los supuestos listados por Claude. |
| Claude Opus 5.5 (Anthropic), en Claude Code | Se  solicitó a la IA la creación de un documento Word guía que funcionase como resumen y explicación de las clases, funciones y ecuaciones consideradas en los archivos de la carpeta dada por el cuerpo docente. La guía contiene un explicación adicional del modelo matemático pseudo 2D construito, tanto la versión a voltaje fijo (potencioestático) como la versión con corriente fija (galvanoestático). El uso dado a la guía en un inicio fue para el entendimiento de lo programado en los archivos y del modelo pseudo 2D a nivel computacional. Para esta entrega, se utilizó la guía como referencia para la elaboración de la sección de descripción del modelo matemático. Las ecuaciones consideradas relevantes para la inclusión en la sección correspondientes fueron copiadas de ese mismo word (por eso poseen super y subíndices sin necesidad de escribir "^{}") | [modelo.md](modelo.md) | Tal como lo anterior, se evaluó la consistencia de la guía resumen/explicativa con los archivos dentro de la carpeta y con la teoría del modelo de acuerdo con el paper de Barros et al. |
| Claude Opus 5.5 (Anthropic), en Claude Code | En función del documento Word elaborado por Claude respecto a las ecuaciones constituyentes del modelo base y del modificafo, se le hicieron preguntas al mismo Claude sobre la importancia de ciertas ecuaciones, lo que representan en el sistema y sobre la derivación de algunas. Toda esta información fue usada para complementar la sección de descripción matemática del modelo  | [modelo.md](modelo.md) | En cada pregunta hecha a Claude respecto a las ecuaciones que recopiló en el resumen volvía a comparar cada una con el código para evaluar si estaba bien definida. También se evaluaron las respuestas según su coincidencia con la teoría detrás del modelo. |
| Claude Opus 5.5 (Anthropic), en Claude Code | Se le consultó a Claude por los métodos numéricos utilizados en las distintas partes del modelo matemático escrito. Primero se le pidió una lista con los métodos numéricos usados y después se le preguntó por explicaciones para entenderlos de mejor manera. La información entregada se utilizó para desarrollar la sección de métodos numéricos del archivo modelo.md | [modelo.md](modelo.md) | Esta sección solo se pudo comprobar con las mismas revisiones hechas por Claude al momento de consultar por cada método numérico, en las que volvía a leer el código para confirmar su respuesta. |

**a) Prompts o conversaciones (usos distintos del código):** ver [ia/](ia/).

Las conversaciones respecto a la escritura del código, explicación del código, consultas teóricas y demás se encuentra en la carpeta antes referenciada

**b) Cómo usé la información entregada por la IA:**

La información utilizada por la IA se utilizó directamente para la elaboración del código de la modelación, para agilizar la revisión bibliográfica, para resumir información y establecer conexiones entre papers diferentes, para la construcción de tablas de resultados en el formato correcto para el README.md.

**c) Reflexión:**

La IA a día de hoy consta de gran precisión y capacidad para realizar trabajos como este, especialmente a nivel de redacción de código, tanto para la resolución del modelo como para la elaboración de figuras y tablas para la representación de los resultados de manera clara. Los principales fallos que noté en el uso de IA tiene que ver a la hora de entregar información de papers, pues si no se le entrega directamente el documento pdf puede confundir conceptos o información que se encuentra en otros documentos o directamente interpretar cosas que no son así directamente. Por ejemplo, le pregunté por una duda del paper de Pino-Muñoz et al. respecto a cómo consideraba el canal en la celda y lo primero que me dijo fue que el canal participaba de las reacciones y que además cuantificaba las concentraciones de catolito. No obstante, tras compartirle el paper y preguntarle de nuevo se corrijió al decir que en el paper toman como supuesto que el canal no participa de las reacciones. De igual manera, el uso de IA para el manejo de información, creación de carpetas y archivos e incluso para la actualización del repositorio en GitHub es de gran ayuda si se usa de manera correcta.

Declaro que el texto de esta entrega es de mi autoría, que la información anterior es completa y veraz, y que puedo explicar todo el código entregado.

**Firma:** Germán Rifo