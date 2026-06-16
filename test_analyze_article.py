# test_analyze_article.py

from pythonAssessment import (
    count_specific_word,
    identify_most_common_word,
    calculate_average_word_length,
    count_paragraphs,
    count_sentences,
)


def check(label, actual, expected):
    if actual == expected:
        print(f"[PASS] {label}")
    else:
        print(f"[FAIL] {label}: got {actual!r}, expected {expected!r}")


# count_specific_word
check(
    "count_specific_word basic",
    count_specific_word("The cat sat on the mat. The cat ran.", "cat"),
    2,
)

check(
    "count_specific_word case insensitive",
    count_specific_word("Cat cat CAT", "cat"),
    3,
)

check(
    "count_specific_word no match",
    count_specific_word("", "cat"),
    0,
)


# identify_most_common_word
check(
    "identify most common word",
    identify_most_common_word("the cat the dog the cat"),
    "the",
)

check(
    "identify most common empty",
    identify_most_common_word(""),
    None,
)


# calculate_average_word_length
check(
    "average word length",
    calculate_average_word_length("cat dog bird"),
    3.33,
)

check(
    "average word length empty",
    calculate_average_word_length(""),
    0,
)


# count_paragraphs
check(
    "paragraph count",
    count_paragraphs("Para one.\n\nPara two.\n\nPara three."),
    3,
)

check(
    "paragraph empty",
    count_paragraphs(""),
    1,
)


# count_sentences
check(
    "sentence count",
    count_sentences("Hello. How are you? I am fine!"),
    3,
)

check(
    "sentence empty",
    count_sentences(""),
    1,
)

print("\nDone.")