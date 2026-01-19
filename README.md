# Samba Lyrics Analyzer

This project contains a Python script to analyze song lyrics, extract vocabulary, and add it to an Anki deck for learning.

## Setup

### Prerequisites

*   [Conda](https://docs.conda.io/projects/conda/en/latest/user-guide/install/index.html) installed.
*   [Anki](https://apps.ankiweb.net/) installed and running.
*   [AnkiConnect](https://ankiweb.net/shared/info/2055492159) add-on installed in Anki.

### Instructions

1.  **Create and activate the Conda environment:**

    The following commands will create a new Conda environment named `samba-lyrics-env` in the `./conda-env` directory and activate it.

    ```bash
    conda create --prefix ./conda-env python=3.9 -y
    conda activate ./conda-env
    ```

2.  **Install Python libraries:**

    Install the required Python libraries using pip.

    ```bash
    pip install py-ankiconnect mlconjug3 scikit-learn==1.3.0 numpy==1.26.4
    ```

3.  **Run the script:**

    To analyze the lyrics and add words to Anki, run the `process_lyrics.py` script. **Make sure Anki is running with the AnkiConnect add-on enabled.**

    ```bash
    python process_lyrics.py
    ```

    The script will:
    - Connect to Anki and create a new deck called "Portuguese Vocabulary" if it doesn't exist.
    - Loop through each song folder in the `songs` directory.
    - Read the `words.txt` file for each song.
    - For each word, determine if it's a verb and find the infinitive.
    - Add the word to the "Portuguese Vocabulary" deck, skipping duplicates.

## How it Works

The script `process_lyrics.py` searches for subdirectories within the `songs` directory. For each subdirectory, it reads the `words.txt` file and processes each word. It uses the `mlconjug3` library to identify Portuguese verbs and find their infinitive form. The script then connects to a running Anki instance via the AnkiConnect add-on and adds new words to a specified deck. This allows you to easily create flashcards from the vocabulary in the songs you are listening to.
