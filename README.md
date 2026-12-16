
# SterilPlan AI

SterilPlan AI: planificación predictiva del instrumental y la carga de trabajo en una central de esterilización hospitalaria

## Summary

SterilPlan AI es un sistema de apoyo a la decisión para responsables de centrales de esterilización. Usa la programación quirúrgica y el histórico de actividad para hacer tres cosas:

anticipar cuántos equipos de instrumental harán falta,

clasificar cada jornada según su carga de trabajo (baja, media o alta), y

proponer una distribución de tareas por turno y fase del proceso.

El objetivo es reducir retrasos, evitar picos de saturación y aprovechar mejor el personal, el instrumental y los esterilizadores.


## Antecedentes

En una central de esterilización, el trabajo depende de la actividad quirúrgica. Esa actividad cambia cada día por las intervenciones programadas, las urgencias y los tipos de cirugía. Hoy la planificación suele basarse en la experiencia del equipo y en decisiones de última hora.

Esto provoca varios problemas:

picos de carga en descontaminación y esterilización,

falta de equipos concretos de instrumental en momentos críticos,

ciclos de esterilizador poco aprovechados,

retrasos que afectan a quirófano, y

turnos mal dimensionados.

El proyecto nace de mi experiencia en el hospital y de mi formación en Gestión de Ciudades Inteligentes y Sostenibles. Trata la central como un servicio con flujos de recursos que se pueden medir y optimizar, de forma parecida a otros servicios urbanos. Una mejor planificación también reduce el desperdicio de recursos, como ciclos innecesarios, energía, agua y horas extra.


## ¿Cómo se utiliza?

El responsable del servicio abre un panel cada día, o cada semana, y ve cuatro cosas:

Previsión de demanda: cuántos equipos de cada tipo se necesitarán según la programación quirúrgica.

Nivel de carga: cada jornada aparece como baja, media o alta.

Riesgo de retraso: la probabilidad de que una fase o un equipo llegue tarde a quirófano.

Propuesta de reparto: una sugerencia de asignación de personal y de ciclos de esterilizador por turno y fase.

Esta es una situación de ejemplo. Si el sistema detecta que el jueves habrá una carga alta por varias cirugías ortopédicas, avisa con antelación. El responsable puede entonces reforzar un turno, adelantar la preparación de equipos o ajustar los ciclos. La decisión final siempre es suya.

<img src="https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/e69d2ea3-6609-53a8-b929-d4b727a4f96c/89322179-e496-546b-83ba-bb09acabe3bd.jpg" width="300">

Demo 1:

Demo (datos ficticios). La carpeta demo/ contiene un pequeño script en Python que calcula el porcentaje de la carga diaria que corresponde a cada fase del proceso. Los datos son inventados y no proceden de ningún hospital real. Para ejecutarlo: python demo/sterilplan_demo.py.

Suma los minutos de todas las fases (totMinutos).

Para cada fase calcula 100.0 * minutos[i] / totMinutos, que es su porcentaje sobre el total.

Imprime el resultado con dos decimales, igual que el código original.

Con estos datos ficticios, la salida aproximada sería:

Descontaminacion 28.31%

Preparacion y empaquetado 36.19%

Esterilizacion 24.13%

Almacenamiento y distribucion 11.14%

En este ejemplo, la preparación y el empaquetado concentran más de un tercio de la carga. Esa fase sería la primera candidata a reforzar con personal.

Demo 2:

Clasificación de la carga mediante KNN

Se incorpora un modelo de clasificación basado en el algoritmo K-Nearest Neighbors (KNN), utilizando la distancia euclídea para comparar jornadas de trabajo.

El modelo utiliza cinco variables: número de cajas de instrumental recibidas, personal disponible, horas de trabajo, instrumental pendiente y equipos disponibles.

A partir de datos históricos ficticios, identifica las tres jornadas más similares a la jornada que se desea analizar y clasifica su carga de trabajo como baja,

media o alta.

Antes de calcular las distancias se normalizan las variables para evitar que las diferencias de escala alteren los resultados.

La demostración está implementada en Python y utiliza NumPy y Matplotlib. Los datos son simulados y no proceden de ningún hospital real.

Archivo: demo/knn_esterilizacion.py

Datos: demo/datos_esterilizacion.csv

Para ejecutarla:

python -m pip install numpy matplotlib

python demo/knn_esterilizacion.py


## Fuentes y métodos de IA
Datos (en el proyecto real):

programación quirúrgica y tipos de intervención,

registro de equipos de instrumental procesados y su tiempo en cada fase,

tiempos y número de ciclos de esterilizador,

plantilla y turnos,

incidencias y retrasos pasados.

Datos de la demostración: un conjunto ficticio generado para el ejemplo, sin ninguna información de pacientes ni de un hospital real.

Métodos de IA:

| Objetivo                                  | Técnica                        |
| ----------------------------------------- | ------------------------------ |
| Predecir cuántos equipos se necesitan     | Regresión lineal               |
| Clasificar la jornada (baja, media, alta) | Clasificación                  |
| Estimar el riesgo de retraso              | Probabilidad                   |
| Repartir tareas y ciclos                  | Optimización                   |
| Detectar patrones complejos con más datos | Redes neuronales (fase futura) |


Los datos de la demostración están en demo/datos_ficticios.csv

## Desafíos

Calidad de los datos: si el registro es incompleto o inconsistente, las predicciones pierden fiabilidad.

Imprevisibilidad: las urgencias no se pueden anticipar del todo, así que el sistema da estimaciones y no certezas.

Protección de datos: solo se necesitan datos de actividad y de recursos, no de pacientes. Si se usan datos del personal, deben anonimizarse o agregarse y cumplir el RGPD.

Supervisión humana: el sistema recomienda y la persona responsable decide. Ninguna sugerencia puede rebajar los requisitos de seguridad del proceso de esterilización.

Sesgos: un modelo entrenado con un hospital concreto puede no funcionar en otro sin reentrenarlo.

Aceptación del equipo: hay que explicar cómo se calculan las recomendaciones para que el personal confíe en ellas.

## ¿Que viene despues?

Optimizar los recursos humanos con planificación de turnos y descansos.

Hacer un seguimiento del instrumental con trazabilidad, mantenimiento predictivo y detección de equipos incompletos.

Medir indicadores de sostenibilidad, como consumo de energía, agua y productos por ciclo.

Integrar el sistema con la programación quirúrgica en tiempo real.

Aplicar redes neuronales cuando haya datos suficientes.

Extender el modelo a otros hospitales de una misma red sanitaria.

La demo es un punto de partida y que se ampliará con regresión y clasificación cuando haya más datos.


## Agradecimientos

Curso Building AI (Elements of AI y Universidad de Helsinki) por la plantilla y los conceptos.

Mi experiencia profesional en el entorno hospitalario y mi formación en Gestión de Ciudades Inteligentes y Sostenibles.

Guías de formación en procesamiento estéril, como las de HSPA, para describir las fases del proceso.

Herramientas: Python y sus librerías de análisis de datos, para la demostración con datos ficticios.

Utilizada la herramienta de Git en GitHub

Asistencia de IA para redactar y estructurar el proyecto.
