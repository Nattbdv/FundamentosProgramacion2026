print("===== BIENVENIDO, SOY JARVIS =====")
print("Preparare su desayuno, señor.")

opciones = ["Huevo", "Jamon", "Tocino", "Queso", "Cebolla",
            "Tomate", "Champinones", "Salchicha", "Aguacate"]
ingredientes = []
alergias = []
no_gustan = []
resultado = []

print("\nINGREDIENTES DISPONIBLES")
for i in range(9):
    print(i + 1, opciones[i])

respuesta = input("¿Tiene alergias? (si/no): ").lower()
cantidad_alergias = 0

if respuesta == "si":
    cantidad_alergias = int(input("¿Cuantas alergias?: "))
    for i in range(cantidad_alergias):
        alergia = input("Escriba su alergia: ").lower()
        alergias.append(alergia)

cantidad = int(input("¿Cuantos ingredientes desea?: "))

for i in range(cantidad):
    eleccion = int(input("Elija un numero del 1 al 9: "))
    while eleccion < 1 or eleccion > 9:
        print("Opcion no valida.")
        eleccion = int(input("Elija nuevamente: "))
    ingredientes.append(opciones[eleccion - 1])

print("\nCONOZCAMOS SUS GUSTOS")

gusto = input("¿Le gusta la cebolla? (si/no): ").lower()
if gusto == "no":
    no_gustan.append("cebolla")

gusto = input("¿Le gusta el tomate? (si/no): ").lower()
if gusto == "no":
    no_gustan.append("tomate")

gusto = input("¿Le gusta el queso? (si/no): ").lower()
if gusto == "no":
    no_gustan.append("queso")

# FILTRAR INGREDIENTES SEGUN ALERGIAS Y GUSTOS
for i in range(cantidad):
    alimento = ingredientes[i].lower()
    permitido = 1

    for j in range(cantidad_alergias):
        if alimento == alergias[j]:
            permitido = 0

    for j in range(len(no_gustan)):
        if alimento == no_gustan[j]:
            permitido = 0

    if permitido == 1:
        resultado.append(ingredientes[i])

bebidas = ["Jugo de naranja", "Jugo de mango", "Limonada"]
print("\nSELECCIONE SU BEBIDA")
for i in range(3):
    print(i + 1, bebidas[i])

bebida = int(input("Elija su bebida: "))
while bebida < 1 or bebida > 3:
    print("Opcion no valida.")
    bebida = int(input("Elija nuevamente: "))

if bebida == 1:
    bebida_final = bebidas[0]
elif bebida == 2:
    bebida_final = bebidas[1]
else:
    bebida_final = bebidas[2]

postres = ["Hotcakes", "Pan dulce", "Ensalada de frutas"]
print("\nSELECCIONE SU POSTRE")
for i in range(3):
    print(i + 1, postres[i])

postre = int(input("Elija su postre: "))
while postre < 1 or postre > 3:
    print("Opcion no valida.")
    postre = int(input("Elija nuevamente: "))

if postre == 1:
    postre_final = postres[0]
elif postre == 2:
    postre_final = postres[1]
else:
    postre_final = postres[2]

print("\n===== SU DESAYUNO ESTA LISTO =====")
print("INGREDIENTES:")

for i in range(len(resultado)):
    print(resultado[i])

print("Bebida:", bebida_final)
print("Postre:", postre_final)

print("ALERGIAS:")
for i in range(cantidad_alergias):
    print(alergias[i])

print("JARVIS: Disfrute su desayuno, señor.")
