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
