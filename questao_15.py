# São dados de entrada sobre um automóvel: modelo, marca, ano, km inicial, km final,
# litros de combustível consumidos, preço por litro. Faça um algoritmo que escreva os
# dados de saída da seguinte forma:
# modelo_______________________ marca______________ ano________
# distância percorrida ________________
# litros de combustível consumidos _____________
# preço por litro R$ _____________
# total a pagar R$ ______________
# km por litro __________

propriedades_veiculo = {"modelo": str, 'marca': str, 'ano': int, "km_inicial": float, "km_final": float}

propriedades_consumo = {"litros_consumidos": float, 'preco_litro': float}

propriedades = [propriedades_veiculo, propriedades_consumo]

for info in propriedades:
    for dado in info:
        tipo = info[dado]
        
        entrada = input(f'informe {dado} do veículo:')
            
        if tipo == str:
            entrada = str(entrada)
        elif tipo == float:
            entrada = float(entrada)
        elif tipo == int:
            entrada = int(entrada)
        
        info[dado] = entrada
        
distancia = propriedades_veiculo["km_final"] - propriedades_veiculo["km_inicial"]
total_pagar = propriedades_consumo["litros_consumidos"] * propriedades_consumo["preco_litro"]
km_litro = distancia / propriedades_consumo["litros_consumidos"]
        
        
print(f"modelo: {propriedades_veiculo['modelo']:} \nmarca: {propriedades_veiculo['marca']:} \nano: {propriedades_veiculo['ano']:} \ndistância percorrida: {distancia:.2f}Km \nlitros de combustível consumidos: {propriedades_consumo['litros_consumidos']:.2f}L \npreço por litro R$: {propriedades_consumo['preco_litro']:.2f}R$ \ntotal a pagar R$: {total_pagar:.2f}R$ \nkm por litro: {km_litro:2.2f}Km/L")


    

        
 
