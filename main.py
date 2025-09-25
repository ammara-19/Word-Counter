from wordcounter import WordCounter
if __name__ == "__main__":
    try:
        text = input("Enter some text: ")
        wc = WordCounter(text)
        print(wc)  # uses __str__()

    except (TypeError, ValueError) as e:
        print("Error:", e)