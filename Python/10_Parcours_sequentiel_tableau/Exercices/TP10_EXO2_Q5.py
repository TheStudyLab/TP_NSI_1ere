def enumere(tab):
    assert type(tab) == list, "The parameter 'tab' must be a list"

    d = {}
    
    for i in range(len(tab)):
        key = tab[i]
        if key not in d:
            d[key] = []
        d[key].append(i)
        
    return(d)

print(enumere([1, 1, 2, 3, 2, 1]))
