import os
import logger

def render_template(template_path: str, output_path: str, context: dict):
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            template_content = f.read()
        logger.log(f"Template '{template_path}' lu.")
    except FileNotFoundError:
        logger.log(f"ERREUR : Template '{template_path}' non trouvé.")
        return

    content = template_content
    for key, value in context.items():
        placeholder = f"{{{{{key}}}}}"
        content = content.replace(placeholder, str(value))

    missing_vars = [var[2:-2] for var in content.split() if var.startswith('{{') and var.endswith('}}')]
    if missing_vars:
        logger.log(f"ATTENTION : Variables manquantes non remplacées : {missing_vars}")

    if os.path.exists(output_path):
        logger.log(f"ATTENTION : Le fichier '{output_path}' existe déjà.")
        confirm = input("Voulez-vous l'écraser ? (o/n) : ").lower()
        if confirm != 'o':
            logger.log("Rendu annulé par l'utilisateur.")
            return

    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(content)
        logger.log(f"Fichier '{output_path}' généré avec succès.")
    except Exception as e:
        logger.log(f"ERREUR : Écriture impossible dans '{output_path}'. {e}")