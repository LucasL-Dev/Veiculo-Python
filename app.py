Veiculo = str(input("Digite um meio de Transporte"))

match Veiculo:
    case "Carro":
        print ("Veículo Terrestre")
    case "Bicicleta":
        print ("Transporte sustentável")
    case "Avião" | "Helicóptero":
        print ("Transporte aéreo")
    case _:
        print ("Transporte desconhecido")