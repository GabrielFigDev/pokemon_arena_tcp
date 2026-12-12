import random

FATOR_DANO = 0.5

def quem_ataca_primeiro(pokemon_a, pokemon_b):
    if pokemon_a.velocidade > pokemon_b.velocidade:
        return pokemon_a
    if pokemon_b.velocidade > pokemon_a.velocidade:
        return pokemon_b
    return random.choice([pokemon_a, pokemon_b])

def acertou_golpe(golpe):
    return random.randint(1, 100) <= golpe["precisao"]

def calcular_dano(atacante, defensor, golpe):
    dano = golpe["dano"] * (atacante.ataque / defensor.defesa) * FATOR_DANO
    return max(1, round(dano))

def executar_ataque(atacante, defensor, indice_golpe):
    golpe = atacante.ataques[indice_golpe]
    acertou = acertou_golpe(golpe)
    dano = 0

    if acertou:
        dano = calcular_dano(atacante, defensor, golpe)
        defensor.receber_dano(dano)

    return {
        "atacante": atacante.nome,
        "defensor": defensor.nome,
        "golpe": golpe["nome"],
        "dano": dano,
        "hp_defensor": defensor.hp_atual,
    }