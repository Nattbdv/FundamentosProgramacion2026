nombre= "Betsy"
ApellidoPaterno="Duran"
ApellidoMaterno="Valencia"
fechadenacimiento="2008-11-18"
sexo="M"
entidadFederativa="VZ"
final="RBMA0"
Curp=ApellidoPaterno[0:2]+ApellidoMaterno[0:1]+nombre[0:1]
Curp=Curp+fechadenacimiento[2:4]+fechadenacimiento[5:7]+fechadenacimiento[8:10]
Curp=Curp+sexo+entidadFederativa+final

print(Curp.replace("DZ", "DZ"))
print(Curp)
