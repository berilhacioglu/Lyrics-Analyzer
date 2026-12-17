"""
Lyrics Analyzer

Fetches song lyrics using the LRCLIB API and analyzes:
- total words
- unique words
- lexical diversity
- most common words
- repeated lines
- longest/shortest word
- mood
"""

import sys
import requests
import re
from collections import Counter

STOP_WORDS = {
    "a", "an", "the", "and", "or", "but", "of", "to", "in", "on", "at", "for", "from", "by", "with", "is", "am", "are", "was", "were","be",
    "been", "being", "do", "does", "did", "have", "has", "had", "if", "then", "than", "as", "so", "this", "that", "these", "those", "it", "its",
    "i", "me", "my", "mine", "you", "your", "yours", "he", "him", "his", "she", "her", "hers", "we", "our", "ours", "they", "them", "their",
    "im", "ive", "ill", "id", "youre", "youve", "youll", "cant", "dont", "wont", "didnt", "aint", "oh", "ohohohohohohoh", "na", "lalala",
    "lala", "la","yeah", "hey", "whoa", "woah", "ah", "uh"
}

POSITIVE_WORDS = {
    "love", "happy", "sun", "smile", "joy", "dream", "sunshine", "beautiful", "free", "hope", "light", "sweet", "good","heaven",
    "angel", "kiss", "alive", "forever", "dance", "champion", "fight", "fighter", "roar", "rise", "voice", "power", "lover"
}

NEGATIVE_WORDS = {
    "cry", "tears", "alone", "broken", "pain", "hurt", "dark", "lost", "goodbye", "sad", "die", "lonely", "blood", "shadow", "cold",
    "death", "fear", "empty", "rain", "grave", "enemy", "hell"
}


def main():
    artist = input("Enter the artist name: ").strip().upper()
    song = input("Enter the song name: ").strip().upper()

    if not artist or not song:
        sys.exit("Error: Artist name and song title cannot be empty.")

    print(f"\nFetching lyrics for '{song}' by {artist}...")
    lyrics = get_lyrics(artist, song)

    if not lyrics:
        sys.exit("Error: Could not find lyrics for the specified song.")

    analysis = analyze_lyrics(lyrics)

    display_results(artist, song, analysis)



def get_lyrics(artist, song):
    url = "https://lrclib.net/api/get"
    params = {
        "artist_name": artist,
        "track_name": song
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        return data.get("plainLyrics") or data.get("syncedLyrics")

    except requests.RequestException:
        return None




def clean_lyrics(lyrics):
    """
    Remove section labels, punctuation and normalize whitespace.
    """
    if not lyrics:
        return ""

    lyrics = re.sub(r"\[.*?\]", "", lyrics)
    lyrics = re.sub(r"[^\w\s]", "", lyrics)
    words = lyrics.lower().split()
    return " ".join(words)



def count_top_words(text, n=5):
    """
    Return the n most common words excluding stop words.
    """
    if not text:
        return []

    words = [word for word in text.split() if word not in STOP_WORDS]

    return Counter(words).most_common(n)



def count_total_words(text):
    """
    Return the total number of words.
    """

    if not text:
        return 0

    return len(text.split())




def count_unique_words(text):
    """
    Return the number of unique words.
    """
    if not text:
        return 0

    words = text.split()

    unique_words = set()
    for word in words:
        unique_words.add(word)

    return len(unique_words)



def average_words_per_line(lyrics):
    """
    Return the average number of words per non-empty line.
    """

    if not lyrics:
        return 0.0

    lines = [line for line in lyrics.splitlines() if line.strip()]

    if not lines:
        return 0.0

    cleaned = clean_lyrics(lyrics)
    total_words = count_total_words(cleaned)

    return total_words / len(lines)



def find_repeated_lines(lyrics):
    """
    Return repeated lines and how many times they appear.
    """
    if not lyrics:
        return []

    lines = [line for line in lyrics.splitlines() if line.strip()]

    if not lines:
        return []

    line_numbers = []

    for line in lines:
        found = False
        line = line.strip().lower()
        for data in line_numbers:
            if data["line"] == line:
                data["amount"] += 1
                found = True
                break

        if not found:
            line_numbers.append({
                "line": line,
                "amount": 1
            })

    repeated_lines = [
        data for data in line_numbers
        if data["amount"] > 1
    ]

    return repeated_lines


def longest_word(text):
    """Return the longest word."""

    if not text:
        return ""

    words = text.split()

    return max(words, key=len)



def shortest_word(text):
    """Return the shortest word."""

    words = [word for word in text.split() if len(word) > 1]

    if not words:
        return ""

    return min(words, key=len)



def analyze_mood(text):
    """
    Analyzes the overall mood of the lyrics based on positive and negative keyword matches.
    """

    if not text:
        return ""

    words = text.split()
    pos_count = sum(1 for word in words if word in POSITIVE_WORDS)
    neg_count = sum(1 for word in words if word in NEGATIVE_WORDS)

    if pos_count > neg_count:
        return "Positive"
    elif neg_count > pos_count:
        return "Negative"
    else:
        return "Neutral"



def calculate_lexical_diversity(text):
    """Return the lexical diversity percentage."""

    if not text:
        return 0.0

    total = count_total_words(text)
    unique = count_unique_words(text)

    return (unique / total) * 100



def display_results(artist, song, analysis):
    print("=" * 50)
    print(f" SONG ANALYSIS REPORT: '{song.upper()}' BY {artist.upper()}")
    print("=" * 50)

    print(f" Mood                 : {analysis['mood']}")
    print(f" Total Words          : {analysis['total_words']}")
    print(f" Unique Words         : {analysis['unique_words']}")
    print(f" Lexical Diversity    : {analysis['lexical_diversity']:.2f}%")
    print(f" Avg Words per Line   : {analysis['average_words_per_line']:.2f}")

    print("-" * 50)

    print(f" Longest Word         : {analysis['longest_word']}")
    print(f" Shortest Word        : {analysis['shortest_word']}")

    print("-" * 50)

    print(" Most Frequent Words:")
    if analysis["top_words"]:
        for word, count in analysis["top_words"]:
            print(f"   • {word:<15} : {count} time{'s' if count != 1 else ''}")
    else:
        print("   None")

    print("-" * 50)

    print(" Most Repeated Lines:")
    if analysis["repeated_lines"]:
        for line in analysis["repeated_lines"]:
            print(f'   • "{line["line"]}" ({line["amount"]} time{"s" if line["amount"] != 1 else ""})')
    else:
        print("   • None")

    print("=" * 50)



def analyze_lyrics(lyrics):
    cleaned_lyrics = clean_lyrics(lyrics)

    return {
        "total_words": count_total_words(cleaned_lyrics),
        "unique_words": count_unique_words(cleaned_lyrics),
        "lexical_diversity": calculate_lexical_diversity(cleaned_lyrics),
        "top_words": count_top_words(cleaned_lyrics),
        "average_words_per_line": average_words_per_line(lyrics),
        "longest_word": longest_word(cleaned_lyrics),
        "shortest_word": shortest_word(cleaned_lyrics),
        "repeated_lines": find_repeated_lines(lyrics),
        "mood": analyze_mood(cleaned_lyrics),
    }


if __name__ == "__main__":
    main()
