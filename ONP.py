def zamien_na_onp(tekst):
    tekst = tekst.replace(" ", "") #spacje usuwane
    onp = [] # koncowa lista 
    stos = [] #znaki +,- itd
    priorytet = {"+": 1, "-": 1, "*": 2, "/": 2, "neg": 3}
    i = 0 #numer poyzcji znaku
    oczek_liczby = True #wymaganie liczby 

    if not tekst:
        raise ValueError("Wyrazenie jest puste.")

    while i < len(tekst): #dopóki koniec tekstu (pętla główna)
        znak = tekst[i] # znak na pozycji
        if znak in "0123456789.": 
            if not oczek_liczby: #jeśli nie oczekuje liczby, a jest liczba
                raise ValueError("Brakuje operatora.") 
            liczba = "" #tworzenie liczby z znakow
            while i < len(tekst) and tekst[i] in "0123456789.": #zbieranie znakow do liczby
                liczba += tekst[i] #dopisanie z tekstu do liczby
                i += 1 # nastepny znak
            if liczba == "." or liczba.count(".") > 1:#weryfikacja kropek (ilość)
                raise ValueError("Niepoprawna liczba.")
            onp.append(liczba) #dodanie liczby do ONP
            oczek_liczby = False # nie czeka na liczbe
            continue #(następne powtorzenie petli)

        elif znak == "(": 
            if oczek_liczby == False: #gdy nie czeka na liczbe, a jest nawias otwierający
                raise ValueError("Brakuje operatora przed nawiasem.")
            stos.append(znak)

        elif znak == ")":
            if oczek_liczby == True: #gdy czeka na liczbe, a jest nawias zamykający
                raise ValueError("Brakuje liczby przed nawiasem.")
            while len(stos) > 0 and stos[-1] != "(": # dopóki stos nie pusty i ostatni znak nie jest "("
                operator = stos.pop()  # usuniecie z stosu
                onp.append(operator)  # wpisanie do ONP operatora
            if len(stos) == 0: #jesli stos pusty, a nie znaleziono nawiasu otwierającego
                raise ValueError("Brakuje nawiasu otwierajacego.")
            stos.pop() #usuwanie nawiasu z stosu

        elif znak in "+-*/":
            if oczek_liczby == True:
                if znak == "-":
                    stos.append("neg")#negacja
                elif znak != "+":# nie potrzbeny znak 
                    raise ValueError("Brakuje liczby przed operatorem.")
            else:
                while len(stos) > 0: #dopóki nie pusty
                    operator = stos[-1]# ostatni znak na stosie
                    if operator == "(": 
                        break
                    if priorytet[operator] < priorytet[znak]: #jesli operator ma nizszy priorytet niz znak 
                        #to operator ze stosu musi jeszcze poczekać.
                        break
                    stos.pop()
                    onp.append(operator)#Ze stosu do ONP
                stos.append(znak) #dodajemy drugi znak
                oczek_liczby = True #czekamy na liczbe po operatorze
        else:
            raise ValueError("Niedozwolony znak: " + znak)

        i += 1 #kolejny znak

    if oczek_liczby == True: #jeśli na końcu wyrażenia oczekuje liczby, że wyrażenie jest niedokończone
        raise ValueError("Wyrazenie jest niedokonczone.")

    while len(stos) > 0: #dopóki stos nie pusty
        operator = stos.pop() #ostatni znak z stosu
        if operator == "(": #jeśli ( to brak ")"
            raise ValueError("Brakuje nawiasu zamykajacego.")
        onp.append(operator)#dodanie operatora do ONP
    return onp 


def oblicz_onp(onp):
    stos = []
    for element in onp: #dla elementu w ONP
        if element == "neg": #jeśli negacja
            liczba = stos.pop() #pobieramy liczbe ze stosu
            stos.append(-liczba) # dodajemy - do liczby (zmiana znaku)
        elif element in ("+", "-", "*", "/"): #jeśli są to znaki
            b = stos.pop()
            a = stos.pop()
            if element == "+":
                wynik = a + b
            elif element == "-":
                wynik = a - b
            elif element == "*":
                wynik = a * b
            else:
                if b == 0: # jeśli dzielnik zero
                    raise ValueError("Nie mozna dzielic przez zero.")
                wynik = a / b
            stos.append(wynik)#dodaj wynik do stos
        else:
            stos.append(float(element))
    return stos[0]# zwraca pierwszy element stosu, który jest wynikiem końcowym

def start():
    while True:
        tekst = input("Podaj wyrazenie: ")
        if tekst.strip().lower() == "koniec":
            break  
        try:
            onp = zamien_na_onp(tekst)
            print("Postac ONP:", " ".join(onp))
            wynik = oblicz_onp(onp)
            print("Wynik:", wynik)
        except ValueError as blad:
            print("Blad:", blad)
start()
