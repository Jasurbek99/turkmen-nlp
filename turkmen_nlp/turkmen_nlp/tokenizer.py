def tokenization(text):
    # List of punctuation marks to be replaced
    punctuation_marks = '.,!=:;?()%@#+_*/\'\"\\'

    # Create a translation table to replace punctuation with spaces
    translation_table = str.maketrans(punctuation_marks, ' ' * len(punctuation_marks))
    # print(translation_table)
    # for items in translation_table:
    #     print(items,'=',chr(items))
    # Convert the sentence to lowercase and replace punctuation
    text = text.lower().translate(translation_table)

    # Split by any whitespace (handles multiple spaces) – - –-

    tokens=text.split()
    try:
        index=tokens.index('–')
        tokens.remove('–')
    except:
         tokens=tokens
    try:  
        index=tokens.index('-')
        tokens.remove('-')
    except:
        tokens=tokens

    return tokens
# s="men öýe gitdim welin,açarym \"ýok\" eken\.'Cl'–  bu /kompyuter - ling.."

# print(tokenization(s))
