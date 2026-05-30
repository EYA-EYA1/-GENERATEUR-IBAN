# ==========================================================
# Projet : Générateur d'IBAN
# Auteur : Étudiant
# Langage : Python
# Description :
# Ce programme génère un IBAN en calculant la clé
# de contrôle à partir d'un code pays et d'un numéro
# de compte bancaire.
# ==========================================================


# ----------------------------------------------------------
# Fonction : lettre_vers_nombre
# Convertit une lettre en nombre :
# A=10, B=11, ..., Z=35
# ----------------------------------------------------------
def lettre_vers_nombre(lettre):
    return ord(lettre) - ord('A') + 10


# ----------------------------------------------------------
# Fonction : saisir_code_pays
# Saisie de deux lettres majuscules
# ----------------------------------------------------------
def saisir_code_pays():

    while True:
        pays = input("Entrez le code pays (2 lettres majuscules) : ")

        if len(pays) == 2 and pays.isalpha() and pays.isupper():
            return pays

        print("Erreur ! Utilisez des lettres majuscules.")


# ----------------------------------------------------------
# Fonction : saisir_numero_compte
# Saisie d'un numéro de compte de 8 à 10 chiffres
# ----------------------------------------------------------
def saisir_numero_compte():

    while True:
        taille = int(input("Entrez la taille du numero de compte (8-10) : "))

        if 8 <= taille <= 10:
            break

        print("Erreur ! La taille doit être entre 8 et 10.")

    compte = []

    print(f"\nEntrez les {taille} chiffres du compte :")

    for i in range(taille):

        while True:
            chiffre = int(input(f"Chiffre {i + 1} : "))

            if 0 <= chiffre <= 9:
                compte.append(chiffre)
                break

            print("Erreur ! Entrez un chiffre entre 0 et 9.")

    return compte, taille


# ----------------------------------------------------------
# Fonction : calculer_cle_iban
# Calcule la clé IBAN
# ----------------------------------------------------------
def calculer_cle_iban(pays, compte, taille):

    # Conversion du code pays
    code_pays = ""

    for lettre in pays:
        code_pays += str(lettre_vers_nombre(lettre))

    print("\nCalcul de la cle IBAN...")
    print(f"Code pays : {pays} -> {code_pays}")

    # Construction du nombre :
    # code_pays + "00" + numero_compte
    nombre = code_pays + "00"

    for chiffre in compte:
        nombre += str(chiffre)

    print(f"Nombre pour calcul : {nombre}")

    # Calcul progressif du modulo 97
    reste = 0

    for caractere in nombre:
        reste = (reste * 10 + int(caractere)) % 97

    print(f"Reste mod 97 : {reste}")

    cle = 98 - reste

    print(f"Cle IBAN : {cle}")

    return cle


# ----------------------------------------------------------
# Fonction : afficher_iban
# Affiche l'IBAN final
# ----------------------------------------------------------
def afficher_iban(pays, cle, compte, taille):

    print("\nVotre IBAN complet :")

    print(f"{pays}{cle:02d}", end=" ")

    for chiffre in compte:
        print(chiffre, end="")

    print()


# ----------------------------------------------------------
# Programme principal
# ----------------------------------------------------------
def main():

    print("=== GENERATEUR IBAN ===\n")

    pays = saisir_code_pays()

    compte, taille = saisir_numero_compte()

    cle = calculer_cle_iban(pays, compte, taille)

    afficher_iban(pays, cle, compte, taille)


# Lancement du programme
main()