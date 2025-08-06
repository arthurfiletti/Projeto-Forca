import random

# Animais
animais_faceis = [
    "gato", "cachorro", "peixe", "coelho", "vaca",
    "cavalo", "passarinho", "tartaruga", "galinha", "rato"
]

animais_medios = [
    "jacare", "canguru", "girafa", "camaleao", "tamandua",
    "leopardo", "coruja", "lontra", "javali", "pinguim"
]

animais_dificeis = [
    "ornitorrinco", "axolote", "urubu", "pangolim", "quati",
    "gamba", "capivara", "ibis", "suricato", "cefalopode"
]

# Comidas
comidas_faceis = [
    "arroz", "feijao", "pizza", "bolo", "suco",
    "ovo", "pao", "sopa", "milho", "doce"
]

comidas_medias = [
    "lasanha", "brigadeiro", "cuscuz", "hamburger", "moqueca",
    "tapioca", "acaraje", "panqueca", "risoto", "quiche"
]

comidas_dificeis = [
    "strogonoff", "ceviche", "ratatouille", "bouillabaisse", "carbonara",
    "escargot", "cassoulet", "paella", "ossobuco", "jambalaya"
]

# Filmes
filmes_faceis = [
    "avatar", "titanic", "matrix", "shrek", "rocky",
    "carros", "sonic", "divertidamente", "frozen", "gladiador"
]

filmes_medios = [
    "infiltrado", "interestelar", "parasita", "coraline", "mulan",
    "luca", "moana", "frozen", "coringa", "baywatch"
]

filmes_dificeis = [
    "kingsman", "superbad", "hereditario", "panico", "nosferatu",
    "fragmentado", "zootopia", "digimon", "scarface", "crepusculo"
]

# Países
paises_faceis = [
    "brasil", "canada", "japao", "australia", "egito",
    "italia", "india", "mexico", "alemanha", "argentina"
]

paises_medios = [
    "marrocos", "venezuela", "portugal", "suecia", "croacia",
    "uruguai", "belgica", "cuba", "tailandia", "finlandia"
]

paises_dificeis = [
    "bangladesh", "kiribati", "luxemburgo", "moçambique", "tajiquistao",
    "vanuatu", "zimbabue", "azerbaijao", "cazaquistao", "madagascar"
]

forca = [
    """
     _______
    |/      |
    |
    |
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      (_)
    |
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      (_)
    |       |
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      (_)
    |      /|
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      (_)
    |      /|\\
    |
    |
    |___
    """,
    """
     _______
    |/      |
    |      (_)
    |      /|\\
    |      /
    |
    |___
    """,
    """
     _______
    |/      |
    |      (_)
    |      /|\\
    |      / \\
    |
    |___
    """
]

print("--------------------- Bem-Vindo ao jogo da forca ---------------------\n")

pontuacao = 0

resposta = input("Deseja jogar? [S]im [N]ão: ")
while resposta.lower() == 's':
    print("\nEscolha o tema do jogo: ")
    temaEscolhido = input("[A]nimais [C]omidas [F]ilmes [P]aíses: ")

    if temaEscolhido.lower() not in ['a', 'c', 'f', 'p']:
        print("Tema inválido, tente novamente.\n")
        continue

    print("\nEscolha a dificuldade: [F]ácil [M]édia [D]ifícil")
    dificuldade = input("Digite F, M ou D: ").lower()

    if dificuldade == 'f':
        if temaEscolhido.lower() == 'a':
            palavraJogo = random.choice(animais_faceis)
            pontos = 5
        elif temaEscolhido.lower() == 'c':
            palavraJogo = random.choice(comidas_faceis)
            pontos = 5
        elif temaEscolhido.lower() == 'f':
            palavraJogo = random.choice(filmes_faceis)
            pontos = 5
        else:
            palavraJogo = random.choice(paises_faceis)
            pontos = 5
    elif dificuldade == 'm':
        if temaEscolhido.lower() == 'a':
            palavraJogo = random.choice(animais_medios)
            pontos = 10
        elif temaEscolhido.lower() == 'c':
            palavraJogo = random.choice(comidas_medias)
            pontos = 10
        elif temaEscolhido.lower() == 'f':
            palavraJogo = random.choice(filmes_medios)
            pontos = 10
        else:
            palavraJogo = random.choice(paises_medios)
            pontos = 10
    elif dificuldade == 'd':
        if temaEscolhido.lower() == 'a':
            palavraJogo = random.choice(animais_dificeis)
            pontos = 15
        elif temaEscolhido.lower() == 'c':
            palavraJogo = random.choice(comidas_dificeis)
            pontos = 15
        elif temaEscolhido.lower() == 'f':
            palavraJogo = random.choice(filmes_dificeis)
            pontos = 15
        else:
            palavraJogo = random.choice(paises_dificeis)
            pontos = 15
    else:
        print("Dificuldade inválida, tente novamente.\n")
        continue

    listaLetras = list(palavraJogo)
    lista_underlines = ["_"] * len(palavraJogo)
    lista_letras_tentadas = []
    respostasErradas = 0

    while respostasErradas < 6:
        print(forca[respostasErradas])
        print("\n")
        print("       ", end="")
        for x in lista_underlines:
            print(x + " ", end="")
        print("\n")
        print("Letras tentadas: ", end="")
        print(", ".join(lista_letras_tentadas))
        print("\n")
        respostaUsuario = input("Digite uma letra: ").lower()

        if len(respostaUsuario) > 1:
            print("Digite apenas uma letra por vez!\n")
            continue
        elif respostaUsuario in lista_letras_tentadas:
            print("Você já digitou esta letra!\n")
            continue
        elif respostaUsuario not in listaLetras:
            respostasErradas += 1
            lista_letras_tentadas.append(respostaUsuario)
        else:
            for i in range(len(listaLetras)):
                if listaLetras[i] == respostaUsuario:
                    lista_underlines[i] = respostaUsuario
            lista_letras_tentadas.append(respostaUsuario)

        if lista_underlines == listaLetras:
            print(forca[respostasErradas])
            print("\nParabéns, você venceu!")
            print(f"A palavra era {palavraJogo} \n")
            pontuacao += pontos
            break

        if respostasErradas == 6:
            print(forca[respostasErradas])
            print(f"\nVocê perdeu! A palavra era {palavraJogo}\n")
            break

    print(f"Sua pontuação atual é: {pontuacao}\n")
    resposta = input("Deseja jogar? [S]im [N]ão: ")

print(f"Obrigado por jogar! Sua pontuação final foi: {pontuacao}")
