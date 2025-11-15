import emailutils
import os

def analyze_emails(input_file: str, output_dir: str):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"Dossier créé : {output_dir}")

    valid_emails = emailutils.find_emails_in_file(input_file)
    if not valid_emails:
        print("Aucun email valide trouvé.")
        return

    emails_by_domain = {}
    for email in valid_emails:
        domain = emailutils.extract_domain(email)
        if domain:
            if domain not in emails_by_domain:
                emails_by_domain[domain] = []
            emails_by_domain[domain].append(email)

    for domain, emails in emails_by_domain.items():
        output_file = os.path.join(output_dir, f"{domain.replace('.', '_')}.txt")
        try:
            with open(output_file, 'w', encoding='utf-8') as f:
                f.write(f"Emails pour le domaine : {domain}\n")
                f.write("-" * 30 + "\n")
                for email in emails:
                    f.write(email + "\n")
            print(f"Fichier généré : {output_file}")
        except Exception as e:
            print(f"Erreur écriture {output_file} : {e}")

if __name__ == "__main__":
    input_f = 'emails.txt'
    output_d = 'domains'
    analyze_emails(input_f, output_d)