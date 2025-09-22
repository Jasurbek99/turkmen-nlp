
s="men öýe gitdim welin,açarym \"ýok\" eken\.'Cl' – bu /kompyuter - ling.." # input("text giriz:")
def tokenization(sentence ):
    dyngy_belgiler='.,!=:;?()%@#+_*/\'\"\\'
    for symbol in dyngy_belgiler:
        if symbol in sentence:
            sentence=sentence.replace(symbol,' ')
    return sentence.split()
def stop_word_removal(sozler):
    many_anlatmayan_sozler=[]
    with open('stop_words_turkmen2.txt') as file:
        many_anlatmayan_sozler=file.readlines()
    for i in range(0,len(many_anlatmayan_sozler)):
        many_anlatmayan_sozler[i]=many_anlatmayan_sozler[i].strip()
    for soz in sozler:
        if soz in many_anlatmayan_sozler:
            sozler.remove(soz)
    return sozler
print("netije:",s)
tokenlar=tokenization(s)
tokenlar=stop_word_removal(tokenlar)
print(tokenlar)



