import re
import nltk
import math
import heapq
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize, sent_tokenize

nltk.download('wordnet')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('averaged_perceptron_tagger_eng')

stop_words = set(stopwords.words('english'))
word_lemmatizer = WordNetLemmatizer()

# Get the frequency of each word
def get_word_frequency(tokenized_words):
    word_frequency = {}
    for word in tokenized_words:
        if word not in word_frequency:
            word_frequency[word] = 1
        else:
            word_frequency[word] += 1
    return word_frequency

# POS tagging
def pos_tagged_words(sentence):
    pos_tagged_sentence = nltk.pos_tag(sentence.split())
    pos_tag_noun_verb = []
    for word, pos in pos_tagged_sentence:
        if pos in ['NN', 'NNS', 'NNP', 'NNPS']:
            pos_tag_noun_verb.append(word)
        elif pos in ['VB', 'VBD', 'VBG', 'VBN', 'VBP', 'VBZ']:
            pos_tag_noun_verb.append(word)
    return pos_tag_noun_verb

# TF score
def get_tf_score(word, sentence):
    return sentence.count(word) / len(sentence.split())

# IDF score
def get_idf_score(word, sentences):
    no_of_sentences_containing_word = 0
    for sentence in sentences:
        sentence = re.sub(r'[^a-zA-Z0-9]',' ',sentence)
        sentence = re.sub(r'\d+', '', sentence)
        sentence = sentence.split()
        if word in sentence:
            no_of_sentences_containing_word += 1
    return math.log10((len(sentences)+1) / (no_of_sentences_containing_word+1))

# Word TF-IDF score
def word_tfidf_score(word_frequency, word, sentences, sentence):
    word_idf = []
    tf = get_tf_score(word, sentence)
    idf = get_idf_score(word,sentences)
    tfidf = tf * idf
    return tfidf

# Sentence score
def get_sentence_score(sentence, word_frequency, sentences):
    score = 0
    sentence = re.sub(r'[^a-zA-Z0-9]',' ',sentence)
    sentence = re.sub(r'\d+', '', sentence)
    pos_tagged_sentence = pos_tagged_words(sentence)
    
    for word in pos_tagged_sentence:
        if word.lower() not in stop_words and word not in stop_words and len(word)>1:
            score = score + word_tfidf_score(word_frequency, word, sentences, sentence)
    return score


# Getting the most important sentences
def get_important_sentences(sentences, word_frequency):
    sentence_scores = {}
    for sentence in sentences:
        sentence_scores[sentence] = get_sentence_score(sentence, word_frequency, sentences)
    return sentence_scores

# Getting the summary
def get_summary(sentences, sentence_scores, n):
    summary_sentences = heapq.nlargest(n, sentence_scores, key=sentence_scores.get)
    summary = ' '.join(summary_sentences)
    return summary

# Main summarization function function
def extractive_summarize(text, n):

    # Tokenize the text into sentences(for future use)
    sentences = sent_tokenize(text)
    no_of_sentences = len(sentences)

    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z0-9]',' ',text)
    text = re.sub(r'\d+', '', text)

    # Tokenize the text into words
    tokenized_words_with_stopwords = word_tokenize(text)
    tokenized_words_without_stopwords = [word.lower() for word in tokenized_words_with_stopwords if word not in stop_words]
    
    word_frequency = get_word_frequency(tokenized_words_without_stopwords)
    sentence_scores = get_important_sentences(sentences, word_frequency)
    summary = get_summary(sentences, sentence_scores, n)
    return summary
