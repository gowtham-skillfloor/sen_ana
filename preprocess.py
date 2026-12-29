import nltk

nltk.download('stopwords')  # Stop Words in English
nltk.download('wordnet')  # Vocabulary for Lemmatization
nltk.download('punkt')  # Tokenizer Rules
nltk.download('punkt_tab')

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import re

def process_review(review):
    # Convert the review into lower case
    review_lower = review.lower()

    # Remove punctuations, numbers and convert contractions into normal form
    text = re.sub(r"n't\b", " not", review_lower)  # Converts "don't" to "do not"
    text = re.sub(r"[^a-z\s]", "", text)  # Removes anything other than alphabets and single whitespace
    text = re.sub(r"\s+", " ", text).strip()  # Replace excessive white space with single white space
    
    # Tokenize the review: convert sentences into words
    words = word_tokenize(text)

    # Remove stop words
    stop_words = set(stopwords.words("english")) - {"not", "no", "nor"}
    stop_words_removed = [word for word in words if word not in stop_words]

    # Lemmatization
    lemmatizer = WordNetLemmatizer()
    lemmatized_tokens = [lemmatizer.lemmatize(token, pos='n') for token in stop_words_removed]

    # Put together left over words
    return " ".join(lemmatized_tokens)

if __name__ == '__main__':
    print(process_review("The product was really good!!!"))