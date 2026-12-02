def indice(e, l):
    i = 0
    continuer = True
    
    while i < len(l) and continuer:
        if l[i] == e:
            continuer = False
        else:
            i += 1
        
    return(i)
