# Türkmen dilindäki atlary ýöňkemede üýtgedýän programma
def yokneme_uytgetmek(at, yolneme, kopluk=False):
    # Menlik, senlik, onluk üçin goşulmalar
    menlik_birlik = ["ym", "im", "um", "üm", "m"]
    menlik_kopluk = ["ymyz", "imiz", "umyz", "ümiz", "myz", "miz"]
    
    senlik_birlik = ["yň", "iň", "uň", "üň", "ň"]
    senlik_kopluk = ["yňyz", "iňiz", "uňyz", "üniz", "ňyz", "ňiz"]
    
    onluk_birlik = ["y", "i"]
    onluk_kopluk = ["lary", "leri"]

    # Ýogyn ýa-da inçe çekimli harplary ýüze çykarmak
    # Sözüň iň soňky çekimli harpy
    penji = ""
    for harpy in reversed(at):
        if harpy in 'aouy':
            penji = harpy  # Ýogyn çekimli harplar
            break
        elif harpy in 'eiyöüä':
            penji = harpy  # Inçe çekimli harplar
            break
        else:
            continue  # Çekimsiz harplary göz öňünde tutmaň

    # Dymyk sesleri açyk seslere öwürmek
    if at[-1] in ["ç", "k", "p", "t"]:
        if at[-1] == "ç":
            at = at[:-1] + "j"  # "ç" -> "j"
        elif at[-1] == "k":
            at = at[:-1] + "g"  # "k" -> "g"
        elif at[-1] == "p":
            at = at[:-1] + "b"  # "p" -> "b"
        elif at[-1] == "t":
            at = at[:-1] + "d"  # "t" -> "d"

    # Ýogyn çekimli harplar bilen gutaran sözler üçin
    if penji in 'aouy':  # Ýogyn çekimliler
        if yolneme == "menlik":
            if kopluk:
                yokneme = menlik_kopluk[0]  # Aýlygymyz
            else:
                yokneme = menlik_birlik[0]  # Aýlygym
        elif yolneme == "senlik":
            if kopluk:
                yokneme = senlik_kopluk[0]  # Aýlygyňyz
            else:
                yokneme = senlik_birlik[0]  # Aýlygyň
        elif yolneme == "onluk":
            yokneme = onluk_birlik[0]  # Aýlygy
    else:  # Inçe çekimliler üçin
        if yolneme == "menlik":
            if kopluk:
                yokneme = menlik_kopluk[1]  # Aýlyklar
            else:
                yokneme = menlik_birlik[1]  # Aýlyk
        elif yolneme == "senlik":
            if kopluk:
                yokneme = senlik_kopluk[1]  # Aýlyk
            else:
                yokneme = senlik_birlik[1]  # Aýlyk
        elif yolneme == "onluk":
            yokneme = onluk_birlik[1]  # Aýlyk

    # Netijede, goşulan ýöňkemäni söze ýapyşdyrýarys
    return at + yokneme

# Testler
at=input("soz giriz=")
print("Menlik, birlik:", yokneme_uytgetmek(at, "menlik"))  # Aýlygym
print("Menlik, köplük:", yokneme_uytgetmek(at, "menlik", kopluk=True))  # Aýlygymyz
print("Senlik, birlik:", yokneme_uytgetmek(at, "senlik"))  # Aýlygyň
print("Senlik, köplük:", yokneme_uytgetmek(at, "senlik", kopluk=True))  # Aýlygyňyz
print("Onluk, birlik:", yokneme_uytgetmek(at, "onluk"))  # Aýlygy
print("Onluk, köplük:", yokneme_uytgetmek(at, "onluk", kopluk=True))  # Aýlyklary
