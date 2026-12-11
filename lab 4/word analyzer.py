
import re  
def analyze(text):
    """Return a dict {word: count} for all words in text."""

    words = re.findall(r"\b\w+\b", text.lower())
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1    
    return freq


def word_count(text):
    words = re.findall(r"\b\w+\b", text.lower())
    return len(words)                    



def unique_count(freq):
    return len(freq)                      



def show_frequencies(freq):
    print("\nWord frequencies:")
    print(f"{'Word':<15} {'Count'}")
    print("-" * 25)
    for word, count in sorted(freq.items(), key=lambda x: (-x[1], x[0])):
        print(f"{word:<15} {count}")




def most_frequent(freq):
    if not freq:
        return []
    max_count = max(freq.values())        
    return [w for w, c in freq.items() if c == max_count]



def least_frequent(freq):
    if not freq:
        return []
    min_count = min(freq.values())       
    return [w for w, c in freq.items() if c == min_count]



def more_than(freq, threshold=5):
    return [w for w, c in freq.items() if c > threshold]



def contains(freq, word):
    return word.lower() in freq          



def menu():
    text = "Python is easy. Python is powerful. Python is popular."
    freq = analyze(text)                  
    while True:
        print("\n=== Word Frequency Analyzer ===")
        print("1. Enter new text")
        print("2. Word count & unique count")
        print("3. Show all frequencies")
        print("4. Most frequent word(s)")
        print("5. Least frequent word(s)")
        print("6. Words more than N times")
        print("7. Check if a word occurs")
        print("0. Exit")
        choice = input("Choose: ").strip()

        if choice == "1":
            text = input("Paste paragraph: ").strip()
            freq = analyze(text)         
            print(f"Analysed {len(text)} characters.")

        elif choice == "2":
            total = word_count(text)
            uniq = unique_count(freq)
            print(f"\nTotal words:  {total}")
            print(f"Unique words: {uniq}")

        elif choice == "3":
            show_frequencies(freq)

        elif choice == "4":
            result = most_frequent(freq)
            if result:
                print(f"Most frequent: {', '.join(result)} "
                      f"({freq[result[0]]} times)")
            else:
                print("No text analysed yet.")

        elif choice == "5":
            result = least_frequent(freq)
            if result:
                print(f"Least frequent: {', '.join(result)} "
                      f"({freq[result[0]]} times)")
            else:
                print("No text analysed yet.")

        elif choice == "6":
            n = int(input("Threshold: "))
            result = more_than(freq, n)
            if result:
                print(f"Words occurring more than {n} times:")
                for w in sorted(result):
                    print(f"  {w}: {freq[w]}")
            else:
                print(f"No words occur more than {n} times.")

        elif choice == "7":
            w = input("Word to check: ").strip()
            if contains(freq, w):
                print(f"'{w}' occurs {freq[w.lower()]} time(s).")
            else:
                print(f"'{w}' does not occur in the text.")

        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    menu()