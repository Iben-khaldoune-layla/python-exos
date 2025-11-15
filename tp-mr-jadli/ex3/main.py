import fsutils
import string
import unicodedata

def normalize_text(text: str) -> list[str]:
    # Supprime la ponctuation
    cleaned = ''.join(char for char in text if char not in string.punctuation)
    
    # Met en minuscule et normalise les accents
    normalized = unicodedata.normalize('NFKD', cleaned.lower())
    ascii_text = ''.join(c for c in normalized if not unicodedata.combining(c))
    
    return ascii_text.split()

def generate_glossary(directory: str, output_file: str):
    files = fsutils.list_txt_files(directory)
    if not files:
        print("Aucun fichier .txt trouvé.")
        return
        
    content = fsutils.read_files_content(files)
    words = normalize_text(content)
    
    glossary = {}
    for word in words:
        if word in glossary:
            glossary[word] += 1
        else:
            glossary[word] = 1
            
    fsutils.write_glossary(glossary, output_file)

if __name__ == "__main__":
    data_directory = 'data'
    glossary_file = 'glossary.txt'
    generate_glossary(data_directory, glossary_file)