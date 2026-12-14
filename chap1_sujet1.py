


def amdahl(fraction_sequentielle, processeurs):
    "Acceleration selon Amdahl."
    return 1 / (
        fraction_sequentielle
        + (1 - fraction_sequentielle) / processeurs
    )


def gustafson(fraction_sequentielle, processeurs):
    "Acceleration selon Gustafson."
    return processeurs - fraction_sequentielle * (processeurs - 1)


fraction_sequentielle = 0.15
nombre_de_processeurs = [1, 2, 4, 8, 16, 32, 64]

print("Fraction sequentielle :", fraction_sequentielle)
print("Plafond d'Amdahl :", round(1 / fraction_sequentielle, 2), "x")
print()
print("Processeurs | Amdahl | Gustafson")
print("--------------------------------")

for processeurs in nombre_de_processeurs:
    gain_amdahl = amdahl(fraction_sequentielle, processeurs)
    gain_gustafson = gustafson(fraction_sequentielle, processeurs)

    print(
        processeurs,
        "          ",
        round(gain_amdahl, 2),
        "x",
        "  ",
        round(gain_gustafson, 2),
        "x",
    )
