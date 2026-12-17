# LYRICS ANALYZER
    #### Video Demo: https://youtu.be/HNduUQEAUyY
    #### Description:

    The Lyrics Analyzer is a command-line Python application which receives lyrics of a certain song from the LRCLIB API and performs various analyses and calculations on those lyrics. This project was made to show the capabilities of text analysis, work with APIs and the principles of module-based programming by implementing a rather useful program.

    At the start of the program, a user should enter an artist name and a song title. Then, the program requests the lyrics through an HTTP request of the LRCLIB API. In case there are lyrics, they are being used, otherwise - synchronized lyrics. In case none of them exists - the program stops with an error.

    After the lyrics are received, some pre-processing steps are taken. Section labels such as ("[Verse]", "[Chorus]") are being stripped by using regular expressions, punctuation is stripped, all words are being converted to lower case and whitespaces are normalized.

    This program executes a series of analyses of the lyrics:

    Counts the total number of words.
    Counts the number of unique words.
    Calculates lexical diversity – the percentage of unique words from the total number of words.
    Identifies the five most frequent words excluding common English stop words.
    Calculates average number of words per line of lyrics.
    Finds the longest and shortest meaningful words.
    Repeated lyrics detection and counting repetitions.
    Basic mood analysis – positive and negative keywords count.

    The result is printed in the formatted report in the terminal window.

    This program is structured into short reusable functions. Every function does one thing only, that increases readability, maintainability and testability of the code. For example, the following functions: clean_lyrics, count_total_words, count_unique_words, calculate_lexical_diversity each does one thing, while the function analyze_lyrics combines them into one complex operation.

    LRCLIB was selected for this project since it is an open-source library that allows access to song lyrics without API keys and makes the whole project easy to implement. Also, it was decided to perform a simple analysis that involves word-matching based on predefined keyword sets rather than machine learning or some external sentiment analysis tools. Thus, the project uses the basics of Python programming language but still gives interesting output data.

    Alongside the main script, there is another test_project.py file that consists of the unit tests developed with pytest. The tests of external APIs were not included since they cannot be tested due to external dependency.

    In general, the project shows the basics of Python programming language including functions, dictionaries, lists, sets, regular expressions, error handling, communication with API using requests module, text processing and pytest testing.
