# pythonAssessment.py

import re
from collections import Counter


# Count Specific Word

def count_specific_word(text, search_word):
    """
    Counts the number of times search_word appears in text.
    Returns an integer.
    """
    if not text or not search_word:
        return 0

    pattern = r"\b" + re.escape(search_word.lower()) + r"\b"
    matches = re.findall(pattern, text.lower())

    return len(matches)


# Identify Most Common Word

def identify_most_common_word(text):
    """
    Returns the most common word in the text.
    Returns None if the string is empty.
    """
    if not text:
        return None

    words = re.findall(r"\b[a-zA-Z']+\b", text.lower())

    if not words:
        return None

    counts = Counter()

    for word in words:  # for loop
        counts[word] += 1

    return counts.most_common(1)[0][0]


# Calculate Average Word Length

def calculate_average_word_length(text):
    """
    Returns the average word length as a float.
    Ignores punctuation.
    Returns 0 if empty.
    """
    if not text:
        return 0

    words = re.findall(r"\b[a-zA-Z']+\b", text)

    if not words:
        return 0

    total_length = 0

    for word in words:  # for loop
        total_length += len(word)

    average = total_length / len(words)

    return round(average, 2)


# Count Paragraphs

def count_paragraphs(text):
    """
    Counts paragraphs separated by blank lines.
    Returns 1 for an empty string.
    """
    if not text.strip():
        return 1

    paragraphs = re.split(r"\n\s*\n", text.strip())

    count = 0

    for paragraph in paragraphs:  # for loop
        if paragraph.strip():  # if/else
            count += 1
        else:
            continue

    return count

# Count Sentences

def count_sentences(text):
    """
    Counts sentences ending with . ! or ?
    Returns 1 for an empty string.
    Uses a while loop.
    """
    if not text:
        return 1

    count = 0
    index = 0
    sentence_enders = ".!?"

    while index < len(text):  # while loop
        if text[index] in sentence_enders:
            count += 1

            # skip repeated punctuation
            while (
                index + 1 < len(text)
                and text[index + 1] in sentence_enders
            ):
                index += 1

        index += 1

    return count


# Main Program

if __name__ == "__main__":

    article = """
Tech Startup Unveils New NLP Tool

A local tech startup announced today the launch of a new Natural Language
Processing tool. The tool analyzes news articles quickly.

The CEO said the company believes NLP will change the future of news.
Investors are excited about the technology!

Analysts predict rapid growth in the AI market. Will this startup succeed?
Only time will tell.
"""

    while True:  # required while loop
        print("\n===== NEWS ARTICLE ANALYSIS =====")
        print("1. Count a specific word")
        print("2. Find most common word")
        print("3. Calculate average word length")
        print("4. Count paragraphs")
        print("5. Count sentences")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            word = input("Enter a word to search: ")
            count = count_specific_word(article, word)
            print(f'"{word}" appears {count} times.')

        elif choice == "2":
            common_word = identify_most_common_word(article)
            print("Most common word:", common_word)

        elif choice == "3":
            average = calculate_average_word_length(article)
            print("Average word length:", average)

        elif choice == "4":
            paragraphs = count_paragraphs(article)
            print("Number of paragraphs:", paragraphs)

        elif choice == "5":
            sentences = count_sentences(article)
            print("Number of sentences:", sentences)

        elif choice == "6":
            print("Program ended.")
            break

        else:
            print("Invalid choice. Please try again.")