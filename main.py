#### Fonction secondaire

def ispalindrome(p):
    p = str(p).lower()
    p = p.replace(" ", "")
    l = len(p)
    for i in range(l // 2):
        if p[i] != p[l - i - 1]:
            return False
    return True



    

#### Fonction principale


def main():

    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


