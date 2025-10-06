
# Inicio
# Paso 1: Solicitar al usuario las medidas de las piezas del mueble en cms.
medidas_cms = int(input(" Por favor ingresar la medida de la pieza a medir en centimetros:  "))
#Paso 2: Convertir las medidas de centimetros a pulgadas.
#convertir_medidas_en_pulgada =  medidas_en_centimetros / 2.54
medida_pulgada = medidas_cms / 2.54
 
#Paso 3: Mostrar las medidas convertidas al usuario.
# Mostrar mensaje " Las medidas de la pieza ingresada son: ",medidas_en_pulgadas
print("Las medidas de la pieza ingresada es: ", medidas_cms, 'centimetro y', int(medida_pulgada), 'pulgadas')