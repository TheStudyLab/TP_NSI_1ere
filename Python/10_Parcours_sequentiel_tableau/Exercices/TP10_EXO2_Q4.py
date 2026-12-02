def a_doublon(tab):
    assert type(tab) == list, "The parameter 'tab' must be a list"
    
    ToF = False

    # If the list isn't sorted:
    # for i in range(len(tab)):
    #     for j in range(len(tab)):
    #         if tab[i] == tab[j]:
    #             ToF = True
    
    for i in range(len(tab)):
        if i != len(tab) - 1 and tab[i] == tab[i+1]: # To avoid "list index out of range"
            ToF = True
                
    return(ToF)

print(a_doublon([1, 2, 4, 6, 6]))
print(a_doublon([1, 2, 4, 5, 6]))
