transporte = float(input("Costo total del transporte: "))
hospedaje = float(input("Costo total del hospedaje: "))
alimentacion = float(input("Costo total de la alimentación: "))

participantes = int(input("Cantidad de participantes: "))
dias = int(input("Cantidad de días del viaje: "))

costo_total = transporte + hospedaje + alimentacion

costo_por_persona = costo_total / participantes

costo_diario_grupo = costo_total / dias

costo_diario_persona = costo_diario_grupo / participantes

print("\nRESULTADOS")
print("Costo total del viaje:", round(costo_total, 2))
print("Costo del viaje por persona:", round(costo_por_persona, 2))
print("Costo diario del grupo:", round(costo_diario_grupo, 2))
print("Costo diario por persona:", round(costo_diario_persona, 2))