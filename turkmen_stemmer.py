
#filedan goshulmalary okayas
turkmen_goshulmalar=[]
with open('goshulma.txt','r') as file:
    lines=file.readlines()
    turkmen_goshulmalar=[line.strip() for line in lines]
def turkmen_stemmer(soz):
    for suffix in turkmen_goshulmalar:
        if soz.endswith(suffix):
            soz=soz[:-len(suffix)]
    return soz

# print(turkmen_goshulmalar)
s=''
while s!='end':
    s=input("Sozi giriz:=")
    print(turkmen_stemmer(s))