def recherche(elt, tab):
    assert type(elt) == int, "The parameter 'n' must be a integer"
    assert type(tab) == list, "The parameter 'tab' must be a list"
    
    result = []

    for i in range(len(tab)):
        assert type(tab[i]) == int, "The list must contains integer"

        if elt == tab[i]:
            result.append(i)
            
    return(result)
