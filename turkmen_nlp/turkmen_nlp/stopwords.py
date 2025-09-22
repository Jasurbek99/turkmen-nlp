from tokenizer import tokenization
def stop_word_removal(input_data, stop_words_file='stop_words_turkmen.txt',return_type='list'):
    # Load stop words from file into a set for faster lookup
    with open(stop_words_file, 'r', encoding='utf-8') as file:
        many_anlatmayan_sozler = set(line.strip() for line in file)

    if isinstance(input_data, str):
        tokens=tokenization(input_data)
    elif isinstance(input_data, list):
        # If input is already a list, use it as is
        tokens = input_data
    else:
        raise ValueError("Input must be a string or a list.")
    
    # Create a new list with words that are not in the stop words set
    filtered_sozler = [soz for soz in tokens if soz not in many_anlatmayan_sozler]
    if return_type == 'string':
        return ' '.join(filtered_sozler)  # Join list into a string
    elif return_type == 'list':
        return filtered_sozler  # Return the list of filtered tokens
    else:
        raise ValueError("Return type must be either 'string' or 'list'.")
a=['men', 'sen', 'aý', 'pah-pah']
sozlem="aý mena ýadadym. wah-waheý"
print(stop_word_removal(a,return_type='int'))