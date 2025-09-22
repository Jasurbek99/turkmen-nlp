text="josh gosh  josh gosh alma"
a=text.split()
unique_words_count=0
unique_words_list=[]
for i in range(len(a)):
    word=a[i]
    barmy=False
    for j in range(i):
        if word==a[j]:
            barmy=True
            break
    if not barmy:
        unique_words_count=unique_words_count+1
        unique_words_list.append(word)

print('unique words count: ',unique_words_count)
print('unique words list: ',unique_words_list)
