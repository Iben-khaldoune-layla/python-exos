import os

def list_txt_files(directory: str) -> list[str]:
    files_paths = []
    try:
        for filename in os.listdir(directory):
            if filename.endswith('.txt'):
                files_paths.append(os.path.join(directory, filename))
    except FileNotFoundError:
        print(f"Erreur : Le dossier '{directory}' n'existe pas.")
    return files_paths

def read_files_content(files_paths: list[str]) -> str:
    full_content = ""
    for path in files_paths:
        try:
            with open(path, 'r', encoding='utf-8') as f:
                full_content += f.read() + "\n"
        except Exception as e:
            print(f"Erreur en lisant {path}: {e}")
    return full_content

def write_glossary(glossary: dict, output_file: str):
    sorted_words = sorted(glossary.keys())
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            for word in sorted_words:
                f.write(f"{word} : {glossary[word]}\n")
        print(f"Glossaire sauvegardé dans {output_file}")
    except Exception as e:
        print(f"Erreur lors de l'écriture du glossaire : {e}")