#Mini bot de perguntas em Python
print("Olá! Eu sou o Glombers, seu assistente de Python")
print("Digite 'sair' para encerrar a conversa.\n")

while True
    pergunta = input("Você: ").strip().lower()

    if pergunta == "sair":
        print("Glombers: Até mais! Bons estudos!")
        break

    #Respostas pré definitas
    elif "variável" in pergunta:
        print("Glombers: Variáveis são usadas para armazenar valores na memória. Exemplo: nome =  'Ana'")

    elif "Condicional" in pergunta or "if" in pergunta:
        print("Glombers: Condicionais permitem executar código baseado em condicões. Exemplo: \nif x > 10:\n print('maior que 10')")

    elif "laço" in pergunta or "loop" in pergunta or "for" in pergunta:
        print("Glombers: Laços repetem código várias vezes. Exemplo: \nfor i in range(5):\n    print(i)")

    elif "while" in pergunta