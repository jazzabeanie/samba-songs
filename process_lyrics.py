import os
from collections import Counter
import re

def analyze_lyrics(directory):
    lyrics_file = os.path.join(directory, 'lyrics.txt')
    words_file = os.path.join(directory, 'words.txt')

    if os.path.exists(words_file):
        print(f"Skipping {directory} as words.txt already exists.")
        return

    if not os.path.exists(lyrics_file):
        print(f"Skipping {directory} as lyrics.txt does not exist.")
        return

    with open(lyrics_file, 'r') as f:
        text = f.read().lower()

    words = re.findall(r'\b\w+\b', text)
    word_counts = Counter(words)
    sorted_words = sorted(word_counts.keys(), key=lambda word: word_counts[word], reverse=True)

    with open(words_file, 'w') as f:
        for word in sorted_words:
            f.write(f"{word}\n")

    print(f"Processed {directory} and created words.txt")

def main():
    songs_dir = 'songs'
    for subdir in os.listdir(songs_dir):
        subdir_path = os.path.join(songs_dir, subdir)
        if os.path.isdir(subdir_path):
            analyze_lyrics(subdir_path)

if __name__ == "__main__":
    main()
