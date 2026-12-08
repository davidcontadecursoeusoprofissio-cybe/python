#5 Exemplos com break (Parar o laço) 
#for numero in range(1, 10):
    #if numero == 5:
        #print("Achei o 5! Parando...")
        #break
    #print(numero)
# Saída: 1, 2, 3, 4, Achei o 5! Parando...

#for numero in range(1, 10):
    #if numero == 5:
        #print("Achei o 5! parando...")
        #break
    #print(numero)
    
#=====================================
#frutas = ["maçã", "banana", "uva", "manga"]
#for fruta in frutas:
    #if fruta == "uva":
        #print("Uva encontrada no estoque!")
        #break
    #print(f"Verificando: {fruta}")
# Saída: Verificando: maçã, Verificando: banana, Uva encontrada no estoque!


#frutas = ["maçã", "banana", "uva", "manga"]
#for fruta in frutas:
    #if fruta == "uva":
        #print("Uva encontrada no estoque!")
        #break
    #print(f"Verificando: {fruta}")
    
#=====================================================

#palavra = "abacaxi"
#for letra in palavra:
    #if letra == "x":
        #print("Letra 'x' encontrada. Execução encerrada.")
        #break
    #print(letra)
    #palavra = "abacaxi"
#for letra in palavra:
    #if letra == "x":
        #print("Letra 'x' encontrada. Execução encerrada.") 
        #break
    #print(letra)   
    
#======================================
#senhas_digitadas = ["123", "admin", "python123", "0000"]
#for tentativa in senhas_digitadas:
    #if tentativa == "python123":
        #print("Acesso liberado!")
        #break
    #print("Senha incorreta.")
# Saída: Senha incorreta., Senha incorreta., Acesso liberado!

#senhas_digitadas = ["123","admin", "python123", "0000"]
#for tentativa in senhas_digitadas:
    #if tentativa == "0000":
     #print("Acesso liberado!")
     #break
#print("Senha incorreta.")
#==============================================================


#valores = [10, 20, 35, 50]
#soma = 0
#for v in valores:
    #soma += v
    #if soma > 50:
        #print(f"Limite ultrapassado ({soma}). Parando.")
        #break
    #print(f"Soma parcial: {soma}")
# Saída: Soma parcial: 10, Soma parcial: 30, Limite ultrapassado (65). Parando.


valores = [10,20,35,50]
soma = 0
for v in valores:
    soma += v
    if soma > 20:
        print(f"Soma parcial:( {soma}). parando.")
        break
    print(f"Soma parcial: {soma}")
    #10+20 = 30 +35 =65 passou de 50 , encerrou
    # numeros da =[]
    # soma > 50 = 65
    # soma >20 =30
    #> maior