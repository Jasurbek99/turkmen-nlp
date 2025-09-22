from setuptools import setup, find_packages

setup(
    name='turkmen_nlp',
    version='0.1.0',
    description='A Turkmen NLP library for tokenization, stemming, lemmatization, and POS tagging.',
    author='Jasurbek Ashyrbayew',
    packages=find_packages(),  # Automatically finds the package directories
    include_package_data=True,  # This includes non-Python files
    package_data={
        'turkmen_nlp': ['stop_words_turkmen.txt'],  # Include your stop words file
    },
    install_requires=[],       # List your package dependencies here
)