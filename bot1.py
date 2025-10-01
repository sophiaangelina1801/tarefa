# Mini Bot de Perguntas sobre Fortnite

print("🤖: Olá! Eu sou o Fortbot, seu assistente do jogo Fortnite.")
print("Digite 'sair' para encerrar a conversa.\n")

while True:
    pergunta = input("Você: ").strip().lower()

    if pergunta == "sair":
        print("Fortbot: Até mais! Bom jogo! 👋")
        break

    # Respostas pré-definidas
    elif "vbucks" in pergunta:
        print("🤖: A moeda virtual é conhecida como V-Bucks, que são usados para comprar itens cosméticos na loja de itens e o Passe de Batalha")

    elif "fortnite" in pergunta:
        print("🤖: Um jogo online de batalha onde 100 jogadores lutam até restar apenas um.")

    elif "passe" in pergunta:
        print("🤖: O passe de batalha é um sistema pago que dá recompensas conforme você joga e sobe de nível.")

    elif "battle" in pergunta:
        print("🤖: Battle Royale é um modo onde até 100 jogadores lutam até restar só um (ou uma equipe).")

    elif "skins" in pergunta:
        print("🤖: São visuais que mudam a aparência do seu personagem no jogo.")

    else:
        print("🤖: Hmmm... não entendi. Pergunte sobre V-Bucks, Fornite, Passe de Batalha, Battle Royale ou skins.")
