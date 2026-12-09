cant_afiches = int(input("Cantidad de afiches: "))
precio_afiche = float(input("Precio por afiche: "))

cant_volantes = int(input("Cantidad de volantes: "))
precio_volante = float(input("Precio por volante: "))

impuesto_porcentaje = float(input("Porcentaje de impuesto: "))

costo_afiches = cant_afiches * precio_afiche
costo_volantes = cant_volantes * precio_volante

subtotal = costo_afiches + costo_volantes

impuesto = subtotal * (impuesto_porcentaje / 100)

total = subtotal + impuesto

print("\nRESULTADOS")
print("Costo total de los afiches:", round(costo_afiches, 2))
print("Costo total de los volantes:", round(costo_volantes, 2))
print("Subtotal de la impresión:", round(subtotal, 2))
print("Monto del impuesto:", round(impuesto, 2))
print("Total por pagar:", round(total, 2))10