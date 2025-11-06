"""Ce programme affiche les nombres premiers inférieurs à 100."""
from math import sqrt

#### Fonction secondaire


def isprime(p):
    """Retourne True si p est un nombre premier, sinon False."""
    if p<2:
        return False
    for d in range(2, int(sqrt(p)) + 1):
        if p % d == 0:
            return False
    return True


#### Fonction principale


def main():

    """Affiche les nombres premiers inférieurs à 100."""
    print("Nombres premiers inférieur à 100 : ")
    for n in range(100):
        if isprime(n):
            print(n, end=", ")

    print()


if __name__ == "__main__":
    main()
