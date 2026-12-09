# DESCRIPCIÓN DEL MODELO FÍSICO #

El sistema físico consiste en una celda de flujo de hidrógeno con vanadio que posee: dos electrodos (uno positivo y otro negativo), una membrana en medio, dos canales (uno para H2 y otro para el catolito), la Anode Gas Diffusion Layer (GDL), la Anode Catalyst Layer (ACL) y los tanques en los que se conservan las especies involucradas en la tecnología de almacenamiento^{1,2}. Esta es la base del modelo 1D de referencia y la única modificación que se hace es segmentar el electrodo positivo en Ny bloques en serie, dejando el resto del sistema tal cual se encontraba en lo definido por Barros et al. El sistema completo se divide en dos ejes, uno para representar el espesor de la celda (eje X) y otro para representar la altura de la celda que coincide con el largo del canal y es a través del cual fluye el catolito en el fieltro (eje Y). 

Dentro del sistema se llevan a cabo dos reacciones químicas, una para la carga y otra para la descarga: dependiendo de cual sea el fenómeno se oxidan y se reducen ciertas especies. En el caso de la carga, la reacción es VO²⁺ + H₂O -> VO₂⁺ + 2H⁺ + e⁻, y es la responable de formar H2 en la AGDL por la reducción de los protones y de la oxidación de V(IV) en V(V). No obstante, tanto el esquema físico mostrado en la sección siguiente como el modelo matemático están pensados desde el punto de vista de las reacciones de descarga: VO₂⁺ + 2H⁺ + e⁻ -> VO²⁺ + H₂O y H₂ -> 2H⁺ + 2e⁻, proceso en que H2 se oxida para la liberación de protones y de los electrones que reducirán V(V) en V(IV).

En cuanto a los supuestos considerados, se toman como base la gran mayoría de Barros et al. y Pino-Muñoz et al., ya que, cada segmento en que se divide el eje Y está modelado como un 1D completo. A continuación, se listan los supuestos de las referencias utilizados por Claude Code en la escritura del código del modelo:
    1) Celda isotérmica (supuesto "i")^{1}
    2) La solución es eléctricamente neutra (supuesto "ii" de Barros et al. y "4" de Pino-Muñoz et al.)^{1,2}
    3) La concentración y los gradientes de potencial solo se modelan en el eje horizontal o espesor (supuesto "v")^{1}
    4) Cinética de Butler-Volmer con corrección por transferencia de masa en el cátodo (supuesto "viii")^{1}
    5) Cinética lineal de la oxidación de hidrógeno en el ánodo (supuesto "ix")^{1} 
    6) El electrolito que ingresa a la celda desde el tanque se reparte entre el fieltro y el canal según la resitencia hidráulica de cada camino (supuesto "x")^{1}
    7) La convección dentro del plano se trata con una aproximación flujo pistón (supuesto "xi")^{1}
    8) El agua cruza la membrana, la que a su vez es asumida como selectiva a protones. Sin cruce de vanadio por la membrana (supuesto"xii")^{1}
    9) El catolisto se asume como un fluido Newtoniano incompresible con densidad y viscosidad constantes (supuesto "xiv")^{1}
    10) El canal de gas del ánodo es una condición de borde fija, que cuenta con 100% de humedad relativa y saturación líquida cero (supuesto "xvii")^{1}
    11) Se asume estado estacionario, gradiente constante de agua y cinética lineal para la resolución analítica del sobrepotencial protónico de la ACL (supuesto "xviii")^{1}

El supuesto clave del paper de Barros et al. a partir del cual se propone el modelo pseudo 2D es el "xvi", el cual dice que el tanque que contiene al catolito está perfectamente mezclado y tiene la misma concentración que el canal^{1}. Este supuesto deja de ser considerado para la elaboración del modelo físico de este proyecto mediante la división del eje y la variación de la concentración en cada bloque. 

Junto con los supuestos, la IA también utilizó como fundamentos algunas relaciones o supuestos no numerados en la sección que tiene el paper para los supuestos. Esto se enumeran a continuación^{1}:
    1) La difusividad efectiva se define usando la correlación de Bruggeman para considerar tanto la porosidad y la tortuosidad^{1} 
    2) Se desprecia la permeabilidad hidráulica a través de la membrana (flujo impulsado por la presión)^{1}
    3) El flux de agua depende únicamente del gradiente de concentración y del arrastre electro-osmótico^{1}
    4) En las dos interfases de la membrana se considera que el agua adsorbe y desorbe según los coeficientes de transferencia de masa de cada interfase y la diferencia entre el contenido actual y en equilibrio de agua^{1}

Además de estos, para la modificación característica del pseudo 2D se consideran nuevos supuestos de acuerdo con la programación realizada por Claude Code:
    1) Se considera mezcla completa dentro de cada uno de los segmentos (cada uno modelado como un 1D completo): homólogo a tener una serie de reactores CSRT que aproximan un reactor de flujo pistón
    2) Todos los segmentos poseen el mismo voltaje: esto se fundamenta en que los colectores son equipotenciales, permitiendo el desprecio de la caída óhmica en el eje Y
    3) El acoplamiento de los bloques en el eje Y depende únicamente del movimiento por convección del catolito, es decir, no se consideran: transporte por difusión, transporte por dispersión, corriente iónica ni corriente electrónica
    4) Difusión de especies disueltas: se considera transporte de V(V) por difusión desde el canal hacia el fieltro y transporte de V(IV) por difusión en el sentido opuesto 
    5) No se considera intercambio de caudal a lo largo de del eje vertical: la fracciones del catolito que van por el canal y el fieltro se calculan una sola vez y es fija para todos los segmentos
    6) Suma de flujos molares: en la salida de cada segmento j hay un nodo en el que se suman los flujos molares del canal y del fieltro. Se hace un balance entre lo que entra del canal y del fieltro y lo que el canal cede por difusión
    7) Condiciones de operación: cada segmento se integra durante 200 segundos hasta alcanzar el estado estacionario y se considera un tanque de 1m^3
    8) Ándo se asume constante: el sector del ándodo se considera igual para todos los segmentos en que se divide el electrodo en que se reduce V(V) a V(IV). Se justifica con una alimentación en exceso de hidrógeno
    9) Geometría del serpentín: sólo se considera la geometría real del serpentín en el cálculo de la caída de presión con la que se estima la fracción de catolito que va por el canal. En el modelo programado, el canal se considera recto y paralelo al fieltro

# ESQUEMA FÍSICO #

Con la ayuda de Claude Opus 5.5 (Claude Code) se armó el esquema físico del modelo programado: ![Esquema físico del modelo pseudo-2D](img/esquema_fisico.png). Tal como se ve en la figura, se muestran los flujos de catolito a través del canal y del electrodo en el que el vanadio se reduce (transporte de masa); también se muestra el paso de catolito que va por el canal hacia el electrodo, lo que se intensifica a caudales más altos por el crecimiento desigual de la resistencia al movimiento en ambas vías. También se muestra cómo la densidad de corriente va decreciendo al subir por el eje vertical, coherente con la disminución de la concentración por el consumo del catolito. En la expansión del bloque j se representa también la oxidación de H2 en el otro electrodo, considerando también el movimiento de protones y el movimiento de los electrones en dirección al canal externo para luego dirigirse al fieltro en donde se encuentra el vanadio V para ser reducido.

# DESCRIPCIÓN DEL MODELO MATEMÁTICO #

El modelo pseudo 2D propuesto no modifica ninguna de las ecuaciones contenidas en la carpeta entregada, sino que utiliza lo ya existente en diversas iteraciones según la cantidad de segmentos considerados en el eje Y. Eso sí, el modelo considera la incorporación de una ecuación clave que fue presentada en la Charla Relámpago 2: la ecuación de acoplamiento, la que será explicada más adelante. De esta manera, se exponen a continuación las distintas ecuaciones extraídas de los archivos de la carpeta de referencia que han sido consideradas en la modelación matemática de la celda de flujo en pseudo 2D.

## Ecuación de acoplamiento ##

La ecuación de acoplamiento cumple un rol fundamental en este modelo, ya que, es la base que permite la conexión en serie de los Ny segmentos en el eje vertical del sistema. Está definida de la siguiente manera:

    c_{in,j+1} = c_{mezcla,j}, 

La función de esta ecuación es definir que la concentración definida en el nodo a la salida de cada segmento j (en donde se suman los flujos molares del canal y del fieltro) sea equivalente a la concentración de entrada del nodo siguiente. Esta ecuación marca la diferencia con el modelo 1D que se replica con Ny=1, caso en que la ecuación de acoplamiento no tiene uso.

## Ecuación de difusividad efectiva con corrección de Bruggeman ##

La definición de una difusividad efectiva es de suma relevancia considerando que el transporte de catolito es a través de un fieltro poroso y no liso. La corrección de Bruggeman permite considerar la tortuosidad y la porosidad del recorrido de las especies.

    D_i,eff = D_i · ε^1,5

## Caída de presión en el fieltro y en el canal ##

Para la caída de presión en el fieltro se utiliza la Ley de Darcy con la permeabilidad de Kozeny-Carman:

    ΔP_fieltro = μ · H · Q_ca / (K · t · W), con K = ε d_f² / [K_KC (1 − ε)²]

Para la caída de presión en el canal se considera la ecuación de flujo laminar en serpentín

    ΔP_canal = (ζ_ch · L / D_h + n_codos · ζ_codo) · ρ (Q_ch/n_ch)² / (2 A_ch²) 

Estas ecuaciones son clave para el cálculo de cómo se reparte el catolito en ambos tramos, es decir, definir la fracción de catolito para cada caudal y cada Ny considerado:

    ΔP_fieltro(Q_ca) = ΔP_canal(Q − Q_ca)

La fracción de catolito se calcula entonces como:

    φ = Q_ch / Q = 1 − Q_ca / Q

## Ecuaciones de transporte de especies en el cátodo ##

Para cada una de las especies "i" involucradas en el sistema, es decir, VO²⁺, VO₂⁺, H⁺ y HSO₄⁻ (solución), el flux incluye un término de difusión (movimiento impulsado por un gradiente de concentración) y un término de migración (movimiento de iones impulsado por el efecto de un campo eléctrico).

    N_i = −D_i,eff ∂c_i/∂x − z_i μ_i F c_i ∂Φ_io/∂x

También, para cada especie "i" se plantea y se resuelve un balance de Nernst-Planck incluyendo en cada caso un término adicional que representa la convección en el plano. El balance considera solo la dirección horizontal, es decir, toma una fracción dx junto con el ancho y la altura H para resolver lo siguiente:

    ε ∂c_i/∂t + ∂N_i/∂x = S_i + (u_ip / H) (c_i,T − c_i), con u_ip = Q_ca / (W · t) como la velocidad superficial en el plano

Es importante destacar el último término de la ecuación ((u_ip / H) (c_i,T − c_i)), pues represente el flujo vertical en el bloque que el modelo base no resuelve: es una aproximación del témrino convectivo con solo un paso en la altura H. Tiene relevancia en este proyecto porque justamente lo que se hace es discretizar el eje vertical para tener varios de estos bloques (Ny) de altura H/Ny apilados y conectados en serie de forma tal que la concentración de salida de uno sirve como alimentación del siguiente.

## Ecuaciones de conservación de carga ##

Estas ecuaciones parten de la base que el fieltro en el que se reduce V(V) a V(IV) es un electrodo poroso en el coexisten dos fases conductaras: una fase sólida en la que los electrones llevan la carga (i_el = −σ_eff ∂Φ_el/∂x) y una fase líquida o electrolítica en la que los iones llevan la carga (i_io = −κ ∂Φ_io/∂x). Esto es importante, ya que, durante la reacción de reducción en el proceso de descarga de la celda, los electrones se transfieren de una fase a la otra. Para modelar esto se utiliza el término j_n, así que las ecuaciones usadas para modelar cómo la corriente sale del sólido e ingresa al electrolito son las dos siguientes:

    ∂/∂x (σ_eff ∂Φ_el/∂x) = j_n (sólido)
    ∂/∂x (κ ∂Φ_io/∂x) = −j_n (electrolito)

Cabe destacar que el supuesto de electroneutralidad permite considerar que no haya acumulaciones de carga, con lo que se desprecie la derivada temporal de las ecuaciones y se limitan solo a la derivada espacial.

## Ecuaciones de cinética ##

Se sigue la cinética de Butler-Volmer, aunque con una corrección por la transferencia de masa comentada previamente entre el líquido y el sólido en el electrodo poroso. Se parte de la definición:

    j_n = a i₀ [(c_V4ˢ/c_V4)·e^((1−α)fη) − (c_V5ˢ/c_V5)·e^(−αfη)], con un término de oxidación y otro de reducción

En esta ecuación, "a" corresponde a la superficie de las fibras del sólido por volumen de electrodo poroso, "i₀" corresponde a la densidad de corriente de intercambio, "η" es el sobrepotencial, f=F/(RT), "α" corresponde al coeficiente de transferencia y el término "cˢ/c" es una corrección por la transferencia de masa.

Considerando entonces el movimiento de las especies V(V) y V(IV) entre el electrolito y la fase sólida, se debe aplicar la corrección correspondiente. La ecuación final con la corrección aplicada se describe como:

    j_n = a F k c_V5^(1−α) c_V4^α c_H^(2−2α) [ (c_V4ˢ/c_V4) e^((1−α) f η) − (c_V5ˢ/c_V5) e^(−α f η) ], con η = Φ_el − Φ_io − E_ca y f = F / (RT)
    
Los términos cˢ se derivan de las siguientes expresiones:

    β₀ = k_m · u_ip^0,4
    k_m = 7 D_eff / d_f · (d_f / ν)^0,4
    c_V5ˢ = [Ψ₃ c_V4 + (1 + Ψ₃) c_V5] / (1 + Ψ₃ + Ψ₄)
    c_V4ˢ = [Ψ₄ c_V5 + (1 + Ψ₄) c_V4] / (1 + Ψ₃ + Ψ₄)

## Ecuación potencial de equilibrio ##

Esta ecuación corresponde a la ecuación de Nernst, aunque con tres consideraciones: las concentraciones están en mol/L, consta de una corrección por temperatura y de un factor de actividad ajustado F_y. La ecuación base se define de la siguiente manera:

      E_ca = E⁰(T) + (RT/F) · ln[ F_y · c_V5 · c_H² / (c_V4 · a_w) ]

Con la corrección por temperatura queda como:

    E_ca = 1 + (ΔS_r / F)(T − 298,15) + (RT / F) ln[F_y c_V5 c_H² / (c_V4 a_w)]

La clave de esta ecuación en el modelo pseudo 2D viene de que se utiliza al final de cada segmento para el cálculo de E_ca en los nodos. Con este valor obtenido se calcula el sobrepotencial según se definió con anterioridad (η = Φ_el − Φ_io − E_ca), lo que es relevante también pues este valor se utiliza para el cálculo de la densidad de corriente de intercambio. Por ejemplo, en los primeros segmentos del sistema hay mayor concentración de V(V), lo que se traduce en un mayor E_ca y, en consecuencia, en un sobrepotencial más negativo. Todo esto deriva en una mayor densidad de corriente y es coherente con la teoría, pues la densidad de corriente decrece a medida que se consume el catolito al subir por el eje Y.

## Ecuaciones de la membrana ##

En primer lugar, se resuelve en la membrana el contenido de agua λ, es decir, el número de moles de agua por cada sitio sulfónico. Para esto, es importante mencionar que el transporte de agua en la membrana ocurre por difusión y por arrastre electro-osmótico; la ecuación se define como: 

    ∂λ/∂t + ∂N_λ/∂x = 0, con N_λ = −D_λ(λ) ∂λ/∂x + ξ(λ) i_io / (F c_f)

En segundo lugar, también se define en la membrana el potencial iónico de la siguiente manera:

    ∂/∂x (κ_m(λ) ∂Φ_io/∂x) = 0, con κ_m = F² u_H c_f,   u_H ∝ (f_v − 0,06)^1,5 · exp[15 000/R (1/303,15 − 1/T)] y f_v = λV_w/(λV_w + V_m)

## Ecuaciones constituyentes del lazo modificado ##

El modelo pseudo 2D se sustenta en la función "correr_segmento()" dada en carpeta de electroquímica y permite definir cada uno de los Ny segmentos como una celda 1D completa. La función considera los siguientes puntos clave:
    1) Se utiliza un volumen de tanque de 1m^3 para que sea lo suficientemente grande para asumir que la composición del contenido no cambia
    2) Se redefine la altura del electrodo poroso (H/Ny) después de crear la celda (H) para asegurarse de que el caudal en todo el sistema sea el mismo (los segmentos comparten caudal) 
    3) Al cambiar la altura del fieltro por la redefinición, se vuelven a calcular las variables que dependen de la altura
    4) Se integra durante 200 segundos hasta alcanzar el estado estacionario
    5) Con esto en cuenta, se calcula la salida de cada uno de los segmentos mediante cinco ecuaciones

Las ecuaciones utilizadas por la función correr segmento son:
    1) c̄ = Σ c_k Δx_k / Σ Δx_k, esta ecuación representa la concentración promedio dentro del fieltr; asumiendo el segmento como un reactor CSRT, la concentración promedio es también la concentración del caudal que sale del fieltro

    2) A_seg = W · H / Ny, esta ecuación corresponde al área del segmeno
    
    3) N₀ = −D_eff (c₀ − c_in) / (Δx₀ / 2), esta ecuación corresponde a la Ley de Fick en la cara tanto del canal como del fieltro: representa la difusión del V(V) desde el canal hacia el electrodo poroso
    
    4) c_mezcla = (Q_ca c̄ + Q_ch c_in − A_seg N₀) / Q, esta ecuación representa el punto de mezcla de las concentraciones en el nodo a la salida del fieltro
    
    5) Q_ca (c_in − c̄) + A_seg N₀ = −i A_seg / F, con esta ecuación representa el balance del electorlito consumido en la descarga y permite evaluar el error de Farday

Pasando con el lazo en sí, se construyó la función "correr_celda()" que incluye las ecuaciones necesarias para la segmentación del eje vertical en Ny bloques 1D. A continuación, se presentan las ecuaciones en cuestión:
    1) c_in,j+1 = c_mezcla,j, esta es la ecuación de acoplamiento presentada al inicio de esta sección; permite la conexión en serie de los Ny segmentos

    2) V_j = V = 1,05 V, esta ecuación representa el supuesto de voltaje constante en todos los segmentos del eje vertical (uso de placas conductoras)

    3) I_total = Σⱼ iⱼ · A_seg, esta ecuación representa la corriente total generada por la celda; depende de la densidad de corriente generada en cada segmento

    4) ī = I_total / (Ny · A_seg), esta ecuación corresponde a la densidad de corriente promedio en la celda
    
    5) y_j = (j + ½) H / Ny, esta ecuación se utiliza para graficar la densidad de corriente en función de la posición en el eje vertical 

    6) X_V5 = (c_V5,entrada − c_V5,salida) / c_V5,entrada, esta ecuación representa la conversión del V(V) durante la descarga

    7) error total = |Q (c_V5,in − c_V5,out) − Σ(−iⱼ A_seg / F)| / |Σ(−iⱼ A_seg / F)|, tal como se definió en anteriormente, esta ecuación representa el balance de V(V) y corresponde al error de Farday

## Ecuaciones con la operación galvanostática ##

Para la operación a corriente fija se toma como referencia la corriente entregada por el modelo con operación potenciostática 1D (Ny=1) y se busca el voltaje que permite lograrla según las condiciones correspondientes. 

    g(V) = I_total(V; Ny, Q) − I_obj = 0 -> I_obj = I_total(1,05 V; Ny = 1, Q)

Luego se calcula la diferencia del voltaje entrega por el pseudo 2D con el voltaje de referencia 1D:

    ΔV = V_pseudo-2D − V_1D, con V_1D = 1,05 V

El procedimiento se realiza mediante un método numérico, particulamente "brentq", pero será desarrollado en la sección siguiente.

# MÉTODOS NUMÉRICOS #

Junto con las ecuaciones utilizadas en la resolución matemática y computacional del modelo (expuestas en la sección anterior), también es importante mencionar los métodos numéricos implementados por la IA en la elaboración del código. A continuación se comentan los métodos numéricos usados a lo largo del modelo y se explican según cómo fueron usados por Claude en el planteamiento/resolución del modelo.

## Segmentación del eje Y en Ny bloques en serie ##

Este método representa tanto un método físico como uno numérico, ya que, por un lado, constitye una cadena en serie de bloques 1D (asemejándose a la aproximación de los reactores CSRT al flujo pistón) y, por el otro lado, correpsonde a una discretización del eje Y antes considerado como una sola celda. EL fundamente principal para catalogar la base del modelo pseudo 2D tiene que ver con la definición de la naturaleza de un método numérico de aproximar la solución de un problema, volviéndose más precisa según se robustezca el método. Esto es tal cual lo que sucede con la segmentación, ya que la división en Ny celdas tiene por objetivo aproximar el fenómeno real que ocurre en las celdas de flujo de forma continua, pero lo hace de forma discreta en bloques. Además, la aproximación se vuele más precisa al aumentar el número de segmentos, es decir, mejora al acerca la discretización al modelo continuo, aumentando a la vez el costo computacional del proceso.

Por otra parte, la segmentación del eje vertical presenta una equivalencia matemática con el método de diferencias finitas. Al discretizar el eje Y en Ny segmentos de tamaño Δy = H/N_y mediante el método de diferencias finitas hacia atrás, se pasa de la ecuación continua del fieltro en flujo pistón a una ecuación equivalente al balance de un CSRT; nuevamente se aprecia el símil con la lógica de que los N->infinito reactores CSRT tienden al flujo pistón. Matemáticamente se pasa de Q_ca · dc/dy = r(c) · (W·t) a Q_ca · (c_j − c_j−1)/Δy = r(c_j) · (W·t), que puede reescribirse como  Q_ca · (c_j − c_j−1) = r(c_j) · V_seg.

Finalmente, el método termina de complementarse con el supuesto de que no hay transporte vertical entre segmentos, lo que permite el uso del método de marcha en la dirección de flujo. En base a esto es posible resolver los segmentos como un 1D completo sin estar acoplados entre sí, sino conectados solo mediante la salida del anterior y la alimentación del siguiente.

## Repartición del caudal entre el canal y el fieltro ##

Se ha comentado en secciones anteriores que el reparto del caudal entre las dos vías verticales que tiene el sistema físico (el canal se asume paralelo al fieltro para la modelación) se realiza antes del ingreso a los segmentos de la celda. La asignación a cada ruta se realiza mediante el método de la bisección, el cual es utilizado para encontrar el valor de Q_ca (caudal por el canal) que igual las caídas de presión del electrodo poroso y del canal. Con esto se define también la fracción del catolito que va por el caudal que se presenta como parte de los resultados del modelo según su variación con el número de segmentos y la magnitud del caudal.

## Discretización espacial en el eje X del cátodo y la membrana ##

De acuerdo con el esquema del sistema físico presentado previamente, la celda de flujo está constituida por dos tanques, dos canales, dos electrodos, una membrana, la ACL y la AGDL. La gracia del modelo pseudo 2D viene de utilizar la base del modelo 1D modificando únicamente la sección del electrodo poroso en que se reduce V(V) a V(IV) y la membrana, mientras que todo lo demás se conserva como 0D; cátodo y membrana se discretizan en el eje X. De esta manera, se utiliza el método de volúmenes finitos (FVM) en el fieltro (100 volúmenes con distribución no uniforme) y en la membrana (60 volúmenes con distribución uniforme). Es importante destacar que la asginación de volúmenes de 100 y 60 no fue basada en lo realizado en el paper de Barros et al., sino según lo estipulado en la carpeta entregada con los archivos utilizados para la programación del modelo.

El tema de la distribución en los dos tramos discretizados tiene que ver con cómo se definen los volúmenes: en la membrana los 60 volúmenes son idénticos entre sí, sin embargo, en el fieltro los volúmenes difieren entre el centro y las caras (cerca del canal y cerca de la membrana).

La base del método de volúmenes finitos es que se reemplaza la aproximación de derivadas punto a punto por una integración de la ecuación de conservación sobre cada volumen. Matemáticamente se obtiene lo siguiente:

    ε ∂c/∂t + ∂N/∂x = S
    ε (dc_k/dt) Δx_k  +  (N_k+½ − N_k−½)  −  S_k Δx_k  =  0

Por último, la elección del método tiene que ver con cómo se definen los flujos en el sistema: la salida de un bloque es exactamente igual al flujo de entrada al bloque a su lado, es decir, no hay pérdida de masa al discretizar el eje horizontal. Cabe destacar que, a diferencia del supuesto utilziado en el eje vertical respecto a la exclusividad del transporte por convección, en el eje X el transporte ocurre por difusión y migración de las especies iónicas que constituyen el sistema.

Conectando con el siguiente método, la totalidad de las ecuaciones con las que trabaja el modelo, o sea, los volúmenes mencionados en el tramo discretizado junto con el resto de ecuaciones de los tramos que se mantuvieron del modelo base, se transforman de formal tal que pierdan la dependencia espacial. Es así como se construye un sistema compuesto pot ecuaciones diferencias (dependencia temporal) y ecuaciones algebraicas llamado DAE; se define por la ecuación F(t, y, y′) = 0

## Condiciones inicial consistentes con el DAE ##

El método utilizado en este caso es el método híbrido de Powell mediante fsolve y es fundamental, ya que, si no se realiza no puede ocuparse después el método BDF para la integración en el tiempo. En el método anterior se comentó que después de eliminar la dependencia espacial se obtiene un sistema compuesto por ecuaciones algebraicas y diferenciales. El problema de esta configuración mixta del sistema es que ambas variables diferenciales y algebraicas dependen una de la otra para ser definidas, pero las algebraicas no cambian con el tiempo, son fijas para cada instante según vayan cambiando las diferenciales progresivamente. 

Lo que sucede entonces para mantener las condiciones iniciales consistentes es que en cada instante de tiempo se "avanzan" las variables diferenciales y se resuelven las algebraicas para que cumplan con las restricciones definidas. En la práctica, se definen condiciones iniciales en t=0, luego con "solve_algebraic" se calculan las variables algebraicas según las condiciones iniciales y luego "solve_differential" calcula las variables diferenciales según las algebraicas consistentes con las condiciones impuestas. Esto quiere decir que el fsolve se realiza al principio y luego la consistencia es mantenida por el método BDF descrito a continuación; concretamente se aplica al inicio de cada segmento, pues cada uno funciona como un 1D completo e independiente.

## Integración en el tiempo con BDF ##

Encadenando con lo anterior, BDF recibe una situación inicial en t=0 que es consistente con el DAE, en el que las variables diferenciales se definen según las variables algebraicas, que a su vez se calculan según las condiciones iniciales. De esta manera, se aplica "solve_dae" que funciona en base a BDF y lo que hace es resolver con iteraciones del método de Newton todas las ecuaciones que conforman el DAE; esto permite recalcular en cada instante de tiempo las variables algebraicas para actualizar el comportamiento de las diferenciales. Este método se aplica hasta lograr el estado estacionario después de los 200 segundos de procesamiento.

## Difusividad del agua dentro de la membrana ## 

La difusividad del agua dentro de la membrana D_w(λ) depende directamente del contenido de agua λ y es utilizada para la definición del flux de agua (aporte difusivo) junto con el aporte del transporte por arrastre electro-osmótico: N_λ = −D_w(λ) ∂λ/∂x + (arrastre electro-osmótico). El método numérico utilizado en este caso es el spline cúbico, que consiste en ajustar polinomios de grado tres entre cada par de puntos de una muestra completa, siendo cada polinomio distinto según cuáles sean los puntos tomados. Se construye así una curva sin saltos, sin esquinas y sin cambios bruscos de curvatura.

De esta forma, el método en cuestión reemplaza el ajuste en tres tramos que hace el modelo base del contenido de agua: toma 100 puntos dentro del rango completo de λ y construye un spline cúbico que pasa por los puntos seleccionados. La gracia de utilizar este método es un menor costo computacional y la construcción de una función más sencilla de utilizar por el método BDF; viene del modelo base tomado para construir el pseudo 2D.

## Operación galvanostática ##

Ya se ha comentado previamente que la operación galvanostática consiste en fijar la corriente total en el sistema y buscar el voltaje de celda que permite dar esa corriente para compararlo luego con el voltaje dado por el modelo 1D (Ny=1). El problema es que no es posible asignarle la misma corriente total a todos los segmentos por separado, por lo que la lógica consiste en ajustar el voltaje de la celda hasta que la suma de densidades de corriente de cada segmento suma la corriente total fijada en un comienzo. De esta manera, lo que se busca es  g(V) = I_total(V) − I_obj = 0 y cada simulación implica pasar por todos los Ny con la aplicación de todos los métodos antes descritos y repetir hasta lograr la coincidencia entre la corriente total resultante y la corriente fijada.

Para lograr esto, lo primero que se hace es buscar un tramo en que la función g(V) cambie de signo para así acotar el intervalo de búsqueda de la raíz. Luego, se utiliza el método de Brent que está compuesto por los métodos de bisección, secante e IQI que permiten encontrar la única raíz de g(V) en el intervalo definido. La gracia de combinar tres métodos es asegurar seguridad y rapidez de tal manera de minimizar el costo computacional sin comprometer la convergencia de la solución.

# REFERENCIAS BIBLIOGRÁFICAS #

(1) Barros, J.; Huerta, F.; Pino-Muñoz, C. A. Dynamic Water Transport and the Impact of Membrane Structural Changes in H₂-X Flow Batteries. Manuscrito enviado para publicación, 2026.

(2) Muñoz, C. A. P.; Dewage, H. H.; Yufit, V.; Brandon, N. P. A Unit Cell Model of a Regenerative Hydrogen-Vanadium Fuel Cell. J. Electrochem. Soc. 2017, 164 (14), F1717–F1732. https://doi.org/10.1149/2.1431714jes

# DECLARACIÓN DE IA #

La declaración respecto al uso de IA en este archivo se encuentra documento en el archivo README.md según las instrucciones de la rúbrica.