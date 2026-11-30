def atacar(tacant,defensor):
    daño = random.randit(5 ,20)
    while defensor["vida"]>0:
        defensor["vida"] = defensor["vida"] - daño
    if defensor["vida"]<0:
        defensor["vida"]=0
        

