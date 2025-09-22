def manfiy_musbat(m):
    manfiy =[] 
    musbat =[] 
    if m >0:
        manfiy.append(m)
    elif m < 0:
        musbat.append(m)
    return manfiy, musbat

m = int(input("Raqam kiriting"))
print(manfiy_musbat(m)) 
