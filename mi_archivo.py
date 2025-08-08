question_1 = int(input("¿Te gusta la claridad o la oscuridad? 1)Claridad  2)Obscuridad "))
question_2 = int(input("Cuando mueras, ¿Como quieres ser recordado? 1)El Bueno.  2)El Grande.  3)El Atrevido.  4)El Sabio. "))
question_3 = int(input("¿Que tipo de instrumento te gusta màs?  1)El violin.  2)La trompeta.  3)El piano.  4)La bateria. "))

sumatoria_Grif = 0
sumatoria_Huff = 0
sumatoria_Rave = 0
sumatoria_Slith = 0

if question_1 == 1:
  sumatoria_Rave += 1 #sumatoria_Rave + 1
  sumatoria_Grif += 1 #sumatoria_Grif + 1
elif question_1 == 2:
  sumatoria_Huff += 1 #sumatoria_Huff + 1
  sumatoria_Slith += 1 #sumatoria_Slith + 1
else:
  print("reinicia y escoge una opción valida...")

if question_2 == 1:
  sumatoria_Huff += 2 #sumatoria_Huff + 2
elif question_2 == 2:
  sumatoria_Slith += 2 #sumatoria_Slith + 2
elif question_2 == 3:
  sumatoria_Rave += 2 #sumatoria_Rave + 2
elif question_2 == 4:
  sumatoria_Grif += 2 #sumatoria_Grif + 2
else:
  print("Error 404 mmgvo pajuo")

if question_3 == 1:
  sumatoria_Slith += 4
elif question_3 == 2:
  sumatoria_Huff += 4
elif question_3 == 3:
  sumatoria_Rave += 4
elif question_3 == 4:
  sumatoria_Grif += 4
else:
  print("Selecciona una opción válida...")


print(str(sumatoria_Grif) + " Puntps para Gryffindor")
print(str(sumatoria_Slith) + " Puntps para Slitherin")
print(str(sumatoria_Rave) + " Puntps para Ravenclaw")
print(str(sumatoria_Huff) + " Puntps para Hufflepuff")