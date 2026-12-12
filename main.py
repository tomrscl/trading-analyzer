
# TRADING ANALYZER - Version 1.0
# Premier outil personnel d'analyse de marché

def analyser_marche():
    print("==============================")
    print("       TRADING ANALYZER")
    print("==============================")

    print("\nEntre les 5 derniers prix de clôture.")

    prix = []

    for i in range(5):
        valeur = float(input(f"Prix {i + 1} : "))
        prix.append(valeur)

    # Calcul de la moyenne
    moyenne = sum(prix) / len(prix)

    # Dernier prix
    dernier_prix = prix[-1]

    print("\n======= RESULTATS =======")
    print(f"Dernier prix : {dernier_prix}")
    print(f"Moyenne mobile : {moyenne:.2f}")

    # Analyse simplifiée
    if dernier_prix > moyenne:
        print("Situation : Prix au-dessus de la moyenne")
    elif dernier_prix < moyenne:
        print("Situation : Prix sous la moyenne")
    else:
        print("Situation : Prix égal à la moyenne")

    print("=========================")
    print("Analyse terminee.")


analyser_marche()
