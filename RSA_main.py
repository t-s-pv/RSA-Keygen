import RSA_Schl_gen

weiterMachen=True
while weiterMachen==True : 
    print("Willst du Anfangen oder Aufhören?")
    userEingabe=input("Deine Entscheidung: ")

    match userEingabe :
        case "Aufhören" :
            weitermachen=False
            print("Tschö :)")
            break
        case "Anfangen" : 
            mEingabe=input("Was für ein Inhalt soll verschlüsselt werden? -> m: ")
            bitEingabe=int(input("Soll mit 17 Bit oder 2048 Bit verschlüsselt werden? -> Bit: "))
            while bitEingabe not in (17, 2048) : 
                falscherWert=input(f"Die Eingabe {bitEingabe} war falsch. Bitte schreib entweder 17 oder 2048. o_O? Eingabe: ")
                bitEingabe=int(falscherWert)
                if bitEingabe==17 or bitEingabe==2048: 
                    print("Die Eingabe passt jetzt ^_^")
                    break
            mEingabeKonvert=[ord(c) for c in mEingabe]
            #print(mEingabeKonvert)
            #print(bitEingabe)
            RSA_Schl_gen.rsaKeyGen.verEntSch(mEingabeKonvert, bitEingabe)