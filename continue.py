#5 Exemplos com continue (Pular a vez atual) 
#for numero in range(1, 6):
    #if numero == 3:
        #continue
    #print(numero)
# Saída: 1, 2, 4, 5

#for numero in range(1, 6):
    #if numero == 3:
        #continue
    #print(numero)
    
#================================================
#for n in range(1, 8):
    #if n % 2 == 0:
        #continue  # Pula os pares
    #print(n)
# Saída: 1, 3, 5, 7

#for n in range(1, 8):
    #if n % 2 == 1:
      #continue
    #print(n)
    #1 = 2,4,6 aparecer
    #0 =1,3,5,7
#=======================================================

#texto = "python"
#for letra in texto:
    #if letra in "aeiou":
        #continue
    #print(letra)
# Saída: p, y, t, h, n

#texto = "python"
#for letra in texto:
    #if letra in "aeiou":
        #continue
    #print(letra)
    
#========================================================

#numeros = [10, -5, 20, 0, 15]
#for num in numeros:
    #if num <= 0:
        #continue
    #print(f"Valor válido: {num}")
# Saída: Valor válido: 10, Valor válido: 20, Valor válido: 15

#numeros = [10, -5, 20, 0, 15]
#for num in numeros:
    #if num <= 0:
        #continue
    #print(f"Valor válido: {num}")
    
#=============================================================

#nomes = ["Ana", "", "Carlos", "", "Beatriz"]
#for nome in nomes:
    #if nome == "":
        #continue
    #print(f"Olá, {nome}!")
# Saída: Olá, Ana!, Olá, Carlos!, Olá, Beatriz!

nomes = ["Ana","","Carlos","","Beatriz"]
for nome in nomes:
    if nome == "":
        continue
    print(f"Olá,{nome}! ")
