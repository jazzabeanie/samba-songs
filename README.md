# Samba Lyrics Analyzer

This project contains a Python script to analyze song lyrics. It finds all the unique words in a song's lyrics and lists them in order from most frequent to least frequent.

## Setup

### Prerequisites

*   [Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/index.html) installed.

### Instructions

1.  **Create and activate the Conda environment:**

    The following commands will create a new Conda environment named `samba-lyrics-env` in the `./conda-env` directory and activate it.

    ```bash
    conda create --prefix ./conda-env python=3.9 -y
    conda activate ./conda-env
    ```

2.  **Run the script:**

    To analyze the lyrics, run the `process_lyrics.py` script.

    ```bash
    python process_lyrics.py
    ```

    The script will automatically find any new song directories in the `songs` folder, analyze the `lyrics.txt` file, and create a `words.txt` file with the results.

## How it Works

The script `process_lyrics.py` searches for subdirectories within the `songs` directory. For each subdirectory, it checks for a `lyrics.txt` file. If `lyrics.txt` is found and a `words.txt` file does not already exist, the script will:

1.  Read the `lyrics.txt` file.
2.  Count the occurrences of each word.
3.  Create a `words.txt` file containing the unique words, ordered by frequency (most common first).
