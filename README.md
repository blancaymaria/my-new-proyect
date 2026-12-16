
# SterilPlan AI

SterilPlan AI: planificación predictiva del instrumental y la carga de trabajo en una central de esterilización hospitalaria

## Summary

SterilPlan AI es un sistema de apoyo a la decisión para responsables de centrales de esterilización. Usa la programación quirúrgica y el histórico de actividad para hacer tres cosas:

anticipar cuántos equipos de instrumental harán falta,

clasificar cada jornada según su carga de trabajo (baja, media o alta), y

proponer una distribución de tareas por turno y fase del proceso.

El objetivo es reducir retrasos, evitar picos de saturación y aprovechar mejor el personal, el instrumental y los esterilizadores.


## Background

En una central de esterilización, el trabajo depende de la actividad quirúrgica. Esa actividad cambia cada día por las intervenciones programadas, las urgencias y los tipos de cirugía. Hoy la planificación suele basarse en la experiencia del equipo y en decisiones de última hora.

Esto provoca varios problemas:

picos de carga en descontaminación y esterilización,

falta de equipos concretos de instrumental en momentos críticos,

ciclos de esterilizador poco aprovechados,

retrasos que afectan a quirófano, y

turnos mal dimensionados.

El proyecto nace de mi experiencia en el hospital y de mi formación en Gestión de Ciudades Inteligentes y Sostenibles. Trata la central como un servicio con flujos de recursos que se pueden medir y optimizar, de forma parecida a otros servicios urbanos. Una mejor planificación también reduce el desperdicio de recursos, como ciclos innecesarios, energía, agua y horas extra.


## How is it used?

El responsable del servicio abre un panel cada día, o cada semana, y ve cuatro cosas:

Previsión de demanda: cuántos equipos de cada tipo se necesitarán según la programación quirúrgica.

Nivel de carga: cada jornada aparece como baja, media o alta.

Riesgo de retraso: la probabilidad de que una fase o un equipo llegue tarde a quirófano.

Propuesta de reparto: una sugerencia de asignación de personal y de ciclos de esterilizador por turno y fase.

Esta es una situación de ejemplo. Si el sistema detecta que el jueves habrá una carga alta por varias cirugías ortopédicas, avisa con antelación. El responsable puede entonces reforzar un turno, adelantar la preparación de equipos o ajustar los ciclos. La decisión final siempre es suya.
<img src="https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/e69d2ea3-6609-53a8-b929-d4b727a4f96c/89322179-e496-546b-83ba-bb09acabe3bd.jpg" width="300">

This is how you create code examples:
```
def main():
    fases = ['Descontaminacion', 'Preparacion y empaquetado', 'Esterilizacion',
             'Almacenamiento y distribucion']
    equipos = [42, 42, 38, 30]          # equipos de instrumental procesados en la jornada
    minutos = [610, 780, 520, 240]      # minutos de trabajo dedicados a cada fase (datos ficticios)

    totEquipos = sum(equipos)           # no se necesita en este ejercicio
    totMinutos = sum(minutos)

    for i in range(len(fases)):
        porcentaje = 100.0 * minutos[i] / totMinutos
        print("%s %.2f%%" % (fases[i], porcentaje))

main()
```
Suma los minutos de todas las fases (totMinutos).

Para cada fase calcula 100.0 * minutos[i] / totMinutos, que es su porcentaje sobre el total.

Imprime el resultado con dos decimales, igual que el código original.

Con estos datos ficticios, la salida aproximada sería:
Descontaminacion 28.31%
Preparacion y empaquetado 36.19%
Esterilizacion 24.13%
Almacenamiento y distribucion 11.14%
En este ejemplo, la preparación y el empaquetado concentran más de un tercio de la carga. Esa fase sería la primera candidata a reforzar con personal.

## Data sources and AI methods
Where does your data come from? Do you collect it yourself or do you use data collected by someone else?
If you need to use links, here's an example:
[Twitter API](https://developer.twitter.com/en/docs)

| Syntax      | Description |
| ----------- | ----------- |
| Header      | Title       |
| Paragraph   | Text        |

## Challenges

What does your project _not_ solve? Which limitations and ethical considerations should be taken into account when deploying a solution like this?

## What next?

How could your project grow and become something even more? What kind of skills, what kind of assistance would you  need to move on? 


## Acknowledgments

* list here the sources of inspiration 
* do not use code, images, data etc. from others without permission
* when you have permission to use other people's materials, always mention the original creator and the open source / Creative Commons licence they've used
  <br>For example: [Sleeping Cat on Her Back by Umberto Salvagnin](https://commons.wikimedia.org/wiki/File:Sleeping_cat_on_her_back.jpg#filelinks) / [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
* etc
