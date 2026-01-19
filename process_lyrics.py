import os
from py_ankiconnect import PyAnkiconnect
import mlconjug3

# --- Configuration ---
ANKI_DECK_NAME = "Portuguese Vocabulary"
SONGS_DIRECTORY = "songs"
# --- End Configuration ---

def main():
    """
    Processes words from text files, identifies Portuguese verbs,
    finds their infinitives, and adds them to an Anki deck.
    """
    try:
        anki = PyAnkiconnect()
        if not anki("deckNames"):
            print("Could not connect to Anki. Please ensure Anki is open and the AnkiConnect add-on is installed.")
            return
    except Exception as e:
        print(f"Error connecting to Anki: {e}")
        return

    conjugator = mlconjug3.Conjugator(language='pt')

    # Create the deck if it doesn't exist
    if ANKI_DECK_NAME not in anki("deckNames"):
        anki("createDeck", deck=ANKI_DECK_NAME)
        print(f"Deck '{ANKI_DECK_NAME}' created.")

    # Get existing notes to avoid duplicates
    existing_notes = anki("findNotes", query=f'"deck:{ANKI_DECK_NAME}"')
    existing_words = set()
    if existing_notes:
        notes_info = anki("notesInfo", notes=existing_notes)
        for note in notes_info:
            existing_words.add(note['fields']['Front']['value'])

    print(f"Found {len(existing_words)} existing words in the deck.")

    new_words_added = 0

    for song_folder in os.listdir(SONGS_DIRECTORY):
        song_path = os.path.join(SONGS_DIRECTORY, song_folder)
        if os.path.isdir(song_path):
            words_file = os.path.join(song_path, "words.txt")
            if os.path.exists(words_file):
                with open(words_file, 'r', encoding='utf-8') as f:
                    for line in f:
                        word = line.strip().lower()
                        if not word:
                            continue

                        # Check if the word is a verb and get the infinitive
                        verb_info = conjugator.conjugate(word)
                        if verb_info and verb_info.verb_info:
                            final_word = verb_info.verb_info['infinitive']
                        else:
                            final_word = word
                        
                        # Check for duplicates (and simple plurals)
                        if final_word not in existing_words and final_word + 's' not in existing_words and final_word.rstrip('s') not in existing_words:
                            note = {
                                "deckName": ANKI_DECK_NAME,
                                "modelName": "Basic",
                                "fields": {
                                    "Front": final_word,
                                    "Back": ""
                                }
                            }
                            anki("addNote", note=note)
                            existing_words.add(final_word)
                            new_words_added += 1
                            print(f"Added '{final_word}' to the deck.")

    print(f"\nFinished processing.")
    print(f"Added {new_words_added} new words to the '{ANKI_DECK_NAME}' deck.")

if __name__ == "__main__":
    main()