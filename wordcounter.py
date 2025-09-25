# class WordCounter:
#     def __init__(self, text):
#         self.text = text

#     def word_counter(self):
#         words = self.text.split()
#         counts = {}
#         for w in words:
#             counts[w] = counts.get(w, 0) + 1
#         return counts

class WordCounter:
    def __init__(self, text):
        # Validation checks
        if not isinstance(text, str):
            raise TypeError("Input must be a string.")
        if text.strip() == "":
            raise ValueError("Text cannot be empty.")

        self.text = text
        self.words = self.text.split()
        self.word_list = []   # list of unique words
        self.count_list = []  # corresponding counts

        # Precompute once
        self.count_words()

    def count_words(self):
        """Count frequency of each word (case-sensitive)."""
        for w in self.words:
            if w in self.word_list:
                idx = self.word_list.index(w)
                self.count_list[idx] += 1
            else:
                self.word_list.append(w)
                self.count_list.append(1)

    def __str__(self):
        """Return formatted word counts."""
        result = ["Word Counts:"]
        for i in range(len(self.word_list)):
            result.append(f"{self.word_list[i]}: {self.count_list[i]}")
        return "\n".join(result)