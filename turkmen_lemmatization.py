

suffixes = {
            'noun_suffixes': ['laryň', 'leriň', 'dan', 'den', 'da', 'de', 'lar', 'ler'],
            'verb_suffixes': ['di', 'ýar', 'ýär', 'diň', 'ýärsiň']
        }

def lemmatize( word):

    for suffix in suffixes['noun_suffixes']:
        if word.endswith(suffix):
            return word[:-len(suffix)]  # Strip the suffix

    for suffix in suffixes['verb_suffixes']:
        if word.endswith(suffix):
            return word[:-len(suffix)] + "mek"  # For simplicity, convert to infinitive form

    # If no match, return the word as-is
    return word



words = ["kitaplaryň", "öýlerden", "gidýär", "gitdi", "itler"]
lemmatized_words = [lemmatize(word) for word in words]
print(lemmatized_words)