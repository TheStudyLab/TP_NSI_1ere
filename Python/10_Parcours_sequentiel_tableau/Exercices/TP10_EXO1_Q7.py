def lenght(tab):
    assert type(tab) == list, "The parameter 'tab' must be a list"

    cpt = 0

    while tab[cpt] != False:
        cpt += 1
    
    cpt += 1
    
    return(cpt)

print(lenght([12, 15, 7, 12, 18, "chien", "chat", "fleurs", "tomates", "a", 0]))
