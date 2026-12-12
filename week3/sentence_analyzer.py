"""Week 3 - Objective 3: Sentence Word Analyzer using a reusable function."""

import string


def analyze_sentence(sentence: str) -> tuple[int, str, dict[str, int]]:
    """Return total word count, longest word, and word frequency dictionary."""
    cleaned_words: list[str] = []
    for raw_token in sentence.split():
        word = raw_token.strip(string.punctuation)
        if word:
            cleaned_words.append(word)

    if not cleaned_words:
        return 0, "", {}

    word_count = len(cleaned_words)
    longest_word = max(cleaned_words, key=len)

    word_freq: dict[str, int] = {}
    for word in cleaned_words:
        key = word.lower()
        word_freq[key] = word_freq.get(key, 0) + 1

    return word_count, longest_word, word_freq


def main() -> None:
    sample = input("Enter a sentence to analyze: ").strip()
    if not sample:
        sample = (
            "Python functions organize reusable code, and Python dictionaries "
            "store fast key-value pairs."
        )
        print(f"Using sample sentence: {sample}")

    count, longest, frequencies = analyze_sentence(sample)
    print("\n--- Sentence Analysis ---")
    print(f"Total Words  : {count}")
    print(f"Longest Word : {longest} ({len(longest)} characters)")
    print("Word Frequencies:")
    for word, freq in frequencies.items():
        print(f"  {word:<15}: {freq}")


if __name__ == "__main__":
    main()
