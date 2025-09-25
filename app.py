from wordcounter import WordCounter
class App:
    def run(self):
        q = WordCounter("apple orange apple banana apple orange")
        print("Word counts:", q.word_counter())