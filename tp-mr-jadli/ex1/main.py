import textutils
import os

def main():
    input_file = 'input.txt'
    output_file = 'report.txt'
    
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
            
        textutils.save_report(output_file, content)
        print(f"Rapport généré avec succès : {output_file}")
        
    except FileNotFoundError:
        print(f"Erreur : Le fichier '{input_file}' n'a pas été trouvé.")
    except Exception as e:
        print(f"Une erreur est survenue : {e}")

if __name__ == "__main__":
    main()