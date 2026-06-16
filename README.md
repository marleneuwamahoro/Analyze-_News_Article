# Analyze News Article

A Python-based text analysis tool that performs various Natural Language Processing (NLP) tasks on a news article.

## Features

- Count the occurrences of a specific word.
- Identify the most common word in the text.
- Calculate the average word length.
- Count the number of paragraphs.
- Count the number of sentences.
- Handle edge cases such as empty strings.
- Demonstrate the use of loops and conditional statements.

## Functions

### count_specific_word(text, search_word)
Counts how many times a word appears in the text.

### identify_most_common_word(text)
Returns the most common word in the text.

### calculate_average_word_length(text)
Calculates the average length of words in the text.

### count_paragraphs(text)
Counts the number of paragraphs separated by blank lines.

### count_sentences(text)
Counts the number of sentences ending with `.`, `!`, or `?`.

## Requirements

- Python 3.x

## Files

- `pythonAssessment.py` – Main script containing all functions.
- `test_analyze_article.py` – Test script for verifying functionality.
- `Pipfile` – Dependency management file.
- `Pipfile.lock` – Locked dependency versions.

## Running the Program

Run the main script:

```bash
python3 pythonAssessment.py
```

Run the tests:

```bash
python3 test_analyze_article.py
```

## Technologies Used

- Python
- Regular Expressions (`re`)
- Collections (`Counter`)
- Git and GitHub

## Author

Marlene Uwamahoro