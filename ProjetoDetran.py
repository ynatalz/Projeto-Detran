#Fase 1 - Cadastro de Infração(Inputs)
placa = input()
nome = str(input())
velocidade = int(input())
velocidade_permitida = int(input())
reincidencia = str(input())

#Fase 2 - Classificação da Infração
#2.1 - Classificação com base na velocidade
#2.2 - Cálculo de Penalidades
#2.3 - Suspensão da CNH (T/F)

if velocidade <= velocidade_permitida:
    infracao = "Nenhuma"; multa = 0.00; pontos = 0; cnh_suspensa = False
elif velocidade <= velocidade_permitida * 1.2:
    infracao = "Leve"; multa = 130.16; pontos = 0; cnh_suspensa = False
elif velocidade <= velocidade_permitida * 1.5:
    infracao = "Grave"; multa = 195.23; pontos = 5; cnh_suspensa = False
else:
    infracao = "Gravíssima"; multa = 880.41; pontos = 7; cnh_suspensa = True

#Fase 3 - Verificação de Reincidência
if reincidencia == "Sim" and (infracao == "Grave" or infracao == "Gravíssima"):
    multa_2 = multa * 2
else:
    multa_2 = False

#Fase 4 - Saída do Sistema(Outputs)
print(f"Placa: {placa}")
print(f"Motorista: {nome}")
print(f"Velocidade registrada: {velocidade} km/h")
print(f"Velocidade máxima permitida: {velocidade_permitida} km/h")

if infracao == "Nenhuma":
    print("Infração: Nenhuma. Nenhuma penalidade aplicada.")
else:
    texto_infracao = f"Infração: {infracao} - Multa de R$ {multa:.2f}, {pontos} pontos na CNH"
    if cnh_suspensa:
        texto_infracao += " e suspensão da carteira."
    else:
        texto_infracao += "."
    print(texto_infracao)

if multa_2:
    print("Atenção: Multa DOBRADA por reincidência!")

if cnh_suspensa == True:
    print("Atenção: CNH suspensa! Compareça ao Detran.")
    print("Atenção: Você precisa fazer um curso de reciclagem no Detran.")


#Fase 5 - Pagamento da Multa
pagar_multa = str(input())
if pagar_multa == "Sim" and multa_2 > 0:
    multa_desconto = multa_2 * 0.8
    print(f"Pagamento realizado! Você recebeu um desconto de 20%. Valor final: R$ {multa_desconto:.2f}")
elif pagar_multa == "Sim" and multa > 0:
    multa_desconto = multa * 0.8
    print(f"Pagamento realizado! Você recebeu um desconto de 20%. Valor final: R$ {multa_desconto:.2f}")