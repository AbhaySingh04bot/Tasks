from collections import Counter

def word_analyzer(text):
    words = text.split()
    total = len(words)
    freq = Counter(words)
    longest = max(words, key=len)
    top3 = freq.most_common(3)
    
    print("Total words:", total)
    print("Word frequency:", dict(freq))
    print("Longest word:", longest)
    print("Top 3 frequent words:", top3)


text = "hello world hello python python code world hello"
word_analyzer(text)
