import secrets

def primGen(bits): 
    n=secrets.randbits(bits)|(1<<bits)|1    #Schritt 1: Definiere mögliche Primzahl
    return n

def istPrimZahl(n):                          #Das Miller Rabin Verfahren um Güte von PrimZahl festzulegen                                          
    if n%2==0 : 
        return False
    if n<2 : 
        return False
    if n in (2,3,5,7,11) : return True
    d=n-1
    m=n-1
    k=0
    while m%2==0 :                          #BIgInteger gibts in Python nicht, da Zahlen dynamisch angepasst werden
        m=m//2
        k+=1                                
    for _ in range(40) :  
        a=2+secrets.randbelow(n-3)          #Schritt 2: Lege die Prüfzahl a fest
        b=pow(a,m, n)                       #Schritt 3: Finde b und damit die erhöhte Wahrscheinlichkeit ob es eine PrimZahl ist, Secr kann 0 sein
        if b==1 or b==d : 
            continue                        #Evtl. Prim, Zur nächsten Iteration
        for _ in range(k-1) : 
            b=pow(b,2, n)                 
            if (b==d) :                     
                break                       #Diese Primzahl n hat bestanden, nächster Test
        else :
            return False                    #Zusammengesetz              
    return True                             #Wahrscheinlich Primzahl

def euklidEx(a,b):                          #Erweiterter euklidischer Algorithmus
    x0, x1, y0, y1 = 1, 0, 0, 1             #a*x+b*y=ggT(a,b)
    original_b = b 
    
    while b != 0:
        q = a // b  
        a, b = b, a % b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    d = x0 % original_b
    return d

def verschluesseln (m,e,n):
    return pow(m,e,n)

def entschluesseln (c,d,n):
    return pow(c,d,n)

class rsaKeyGen :
    def verEntSch(m, b):
        e=65537
        message=m
        expo=b
        #1. Generiere gültiges p & q für n=p*q
        p = primGen(expo)
        primZahlP = istPrimZahl(p)
        while primZahlP==False : 
            p = primGen(expo)
            primZahlP=istPrimZahl(p)
            if (p==e) : continue
        print("P ", p)

        q = primGen(expo)
        primZahlQ = istPrimZahl(q)
        while primZahlQ==False : 
            q = primGen(expo) 
            primZahlQ=istPrimZahl(q)
            if (primZahlQ==True) : 
                if (q==p) or (q==e) : 
                    primZahlQ=False                                                         #Muss, da ohne trotzdem While abgebrochen wird, weil Q=Prim -> True
                    print("Doppelte Primzahl gefunden, neue muss berechnet werden")
                    continue
        print("Q ", q)

        #2. Berechne n=p*q
        n=p*q
        print("N ",n)

        #3. Berechne fiN
        fiN=(p-1)*(q-1)
        print("fiN ",fiN)

        #4. Berechne e, sodass ggT(e,fiN)==1 ist, also muss e eine weitere Primzahl sein, wähle 65537, aber nicht primGenMini oder Nicht primGen(), berechnung sonst zu lang                                                                            
        #Umänderung, e wird nicht berechnet sondern ist globale konstante PrimZahl, p und q werden abgeglichen mit e während der Berechnung

        #5. Erweiterter euklidischer-Algorithmus, um d zu berechnen
        d=euklidEx(e, fiN)
        print("d ",d)

        #Zwischen Schritt: Erstelle int-Blöcke aus m-String, m-int darf nicht größer sein als n
        asciiSatz=""
        string_List_asciiZahl=[f"{zahl:03d}" for zahl in message]
        print("Die Liste der ASCII Zahlenworte: ",string_List_asciiZahl)
        for wort in string_List_asciiZahl: 
            asciiSatz=asciiSatz+wort
        print("ASCII Satz: ", asciiSatz)
        laengeN=len(str(n))
        meinBlock=(laengeN-1)// 3 * 3
        kompletterCypherText=[]
        for i in range(0, len(asciiSatz), meinBlock):
            teilString=asciiSatz[i:i+meinBlock]
            if len(teilString)<meinBlock:
                teilString=teilString.ljust(meinBlock,'0')
            tZKonver=int(teilString)
            #6. Verschlüssel Nachricht m
            cypherText=verschluesseln(tZKonver,e,n)
            kompletterCypherText.append(cypherText)
            print("Verschlüsselt: ",cypherText)
        print("Komplette verschlüsselung: ",kompletterCypherText)
        
        #7 Entschlüssel Nachricht m
        entschSatz=""
        for cText in kompletterCypherText:
            entschluesselt=entschluesseln(cText,d,n)
            #Fülle Zahlen wieder korrekt auf mit führenden Nullen
            entschWort=f"{entschluesselt:0{meinBlock}d}"
            entschSatz=entschSatz+entschWort
        print("Entschlüsselter Satz:", entschSatz)
        #Satz jetzt in einzelne ASCII-Buchstaben-Liste eintragen
        laengeEnt=len(entschSatz)
        kompletterMessageText=[]
        for i in range(0, laengeEnt, 3):
            teilStringEnt=entschSatz[i:i+3]
            kompletterMessageText.append(teilStringEnt)
        print("Einzelne ASCII Worte Liste: ", kompletterMessageText)
        ogM=[]
        ogMstr=""
        for strZ in kompletterMessageText: 
            asciiWert=int(strZ) 
            if asciiWert!=0: 
                ogM.append(chr(asciiWert))
        ogMstr="".join(ogM)                 
        print("Deine originale Nachricht war: "+ogMstr)
