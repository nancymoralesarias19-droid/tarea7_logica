personas = int(input("Cantidad de personas: "))
arroz4 = float(input("Gramos de arroz para 4 personas: "))
carne4 = float(input("Gramos de carne para 4 personas: "))
salsa4 = float(input("Mililitros de salsa para 4 personas: "))

factor = personas / 4

arroz = arroz4 * factor
carne = carne4 * factor
salsa = salsa4 * factor

print("\nRESULTADOS")
print("Gramos de arroz necesarios:", round(arroz, 2))
print("Gramos de carne necesarios:", round(carne, 2))
print("Mililitros de salsa necesarios:", round(salsa, 2))