import random
def soldados(defensores, atacantes):
    
    turno = 6 
    if atacantes == 1:
        return "Atacantes perderam"
    elif atacantes == 2:
        atacantes = atacantes - 1
    elif atacantes == 3:
        atacantes = atacantes - 1
    elif atacantes == 4:
        atacantes = atacantes - 1
    elif atacantes == 5:
        atacantes = atacantes - 1
    elif atacantes == 6:
        atacantes = atacantes - 1 
              
        
    if atacantes and defensores < 6:
        if atacantes > defensores:
            turno = defensores
        elif defensores > atacantes:
            turno = atacantes
        else:
            atacantes = turno

        
        for i in range(0, turno):
            atack = atack.randint(1,6)
            defense = defense.randint(1,6)
            
            if atack > defense:
                defensores - 1
                print(f"defensores {defensores} vs atacantes {atacantes}" )
            elif defense > atack:
                atacantes - 1
                print(f"defensores {defensores} vs atacantes {atacantes}" )
    if defensores > atacantes:
        print("Defensores ganharam")
    else:
        print("Atacantes ganharam")
soldados(100, 50)