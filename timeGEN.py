import time

def cronometro():
    print("\n⏳ Start! Pressione Ctrl+C para parar.\n")
    segundos = 0
    try:
        while True:
            mins, segs = divmod(segundos, 60)
            horas, mins = divmod(mins, 60)
            print(f"\rTempo: {horas:02d}:{mins:02d}:{segs:02d}", end="")
            time.sleep(1)
            segundos += 1
    except KeyboardInterrupt:
        print("\n⏹️ Cronômetro parado.")

def timer():
    duracao = int(input("\n⏰ Defina o tempo do timer em segundos: "))
    print(f"Timer iniciado para {duracao} segundos!\n")
    while duracao:
        mins, segs = divmod(duracao, 60)
        horas, mins = divmod(mins, 60)
        print(f"\rTempo restante: {horas:02d}:{mins:02d}:{segs:02d}", end="")
        time.sleep(1)
        duracao -= 1
    print("\n⏰ Tempo esgotado! ⏳")

def main():
    print("=== Cronômetro e Timer ===")
    print("1. Cronômetro (contar para frente)")
    print("2. Timer (contar para trás)")
    print("0. Sair")

    escolha = input("Escolha uma opção: ")

    if escolha == "1":
        cronometro()
    elif escolha == "2":
        timer()
    elif escolha == "0":
        print("Encerrando... tchau! 💖")
    else:
        print("Opção inválida!")

if __name__ == "__main__":
    main()