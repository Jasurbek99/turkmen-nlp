
from nltk.stem import LancasterStemmer
lancaster = LancasterStemmer()

words = ["running", "runner", "runs", "easily", "fairly"]

stems = [lancaster.stem(word) for word in words]

print(stems)

