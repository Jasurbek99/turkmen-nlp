from nltk.stem import PorterStemmer,LancasterStemmer, SnowballStemmer

# Initialize the Porter Stemmer
stemmer = PorterStemmer()
lancaster = LancasterStemmer()
snowball=SnowballStemmer('english')

words = ["running", "runner", "runs", "easily", "fairly"]

porter_stems = [stemmer.stem(word) for word in words]
lancaster_stems = [lancaster.stem(word) for word in words]
snowball_stems=[snowball.stem(word) for word in words]

print("Porter Stemmer:",porter_stems)

print("Lancaster Stemmer:",lancaster_stems)

print("snowball Stemmer:",snowball_stems)

# pip install  nltkPorter Stemmer: ['run', 'runner', 'run', 'easili', 'fairli']
Porter Stemmer: ['run', 'runner', 'run', 'easili', 'fairli']
Lancaster Stemmer: ['run', 'run', 'run', 'easy', 'fair']
snowball Stemmer: ['run', 'runner', 'run', 'easili', 'fair']