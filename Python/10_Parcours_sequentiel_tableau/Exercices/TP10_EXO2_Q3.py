def indices_maxi(tab):
    assert type(tab) == list, "The parameter 'tab' must be a list"

    maxi = tab[0]
    indices = []
    
    for i in range(len(tab)):
        assert type(tab[i]) == int, "The list must contains integer"

        if tab[i] > maxi:
            maxi = tab[i]
            indices = [i]
        elif tab[i] == maxi:
            indices.append(i)
    
    return(maxi, indices)

print(indices_maxi([1, 5, 6, 9, 1, 2, 3, 7, 9, 8]))
