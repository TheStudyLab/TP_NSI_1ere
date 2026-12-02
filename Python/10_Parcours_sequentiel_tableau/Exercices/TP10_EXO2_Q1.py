def recherche(tab, n):
    assert type(tab) == list, "The parameter 'tab' must be a list"
    assert type(n) == int, "The parameter 'n' must be a integer"
    
    lenght = len(tab)
    last_indice = False
    
    for i in range(lenght):
        if tab[i] == n:
            last_indice = i
    
    return(last_indice if last_indice != False else lenght)

print(recherche([2, 5, 6, 7, 2, 8, 9], 2))
print(recherche([2, 5, 6, 7, 2, 8, 9], 4))
