# Calculadora de Consumo de Combustível

def main():
    distancia_km = 300.0
    combustivel_litros = 25.0

    consumo_medio = distancia_km / combustivel_litros

    print("Calculadora de Consumo de Combustível")
    print(f"Distância percorrida: {distancia_km:.2f} km")
    print(f"Combustível gasto: {combustivel_litros:.2f} litros")
    print(f"Consumo médio: {consumo_medio:.2f} km/l")


if __name__ == '__main__':
    main()
