def test_basic(): 
    assert calculer_prix([]) == 0
    assert calculer_prix([1]) == 8
    assert calculer_prix([1, 1]) == 16
    assert calculer_prix([1, 2]) == 15.2
    assert calculer_prix([1,1,1]) == 24
    assert calculer_prix([1,1,1,1]) == 32
    assert calculer_prix([1,2,3]) == 21.6
    assert calculer_prix([3,4,5]) == 21.6
    assert calculer_prix([2,3,4,5]) == 25.6
    assert calculer_prix([1,2,3,4,5]) == 30
    assert calculer_prix([1,1,2,2]) == 30.4


def calculer_prix(panier: list):

    if est_sans_doublon(panier):
        
        if len(panier) == 2:
            return 8 * len(panier) * 0.95
        
        if len(panier) == 3:
            return 8 * len(panier) * 0.90
        
        if len(panier) == 4:
            return 8 * len(panier) * 0.80
        
        if len(panier) == 5:
            return 8 * len(panier) * 0.75

    return len(panier) * 8

def est_sans_doublon(panier: list):
    livres_verifies: list = []
    for livre in panier:
        if livre in livres_verifies:
            return False
        livres_verifies.append(livre)
    return True
