import string

def clean_text(text: str) -> str:
    cleaned = ''.join(char.lower() for char in text if char not in string.punctuation)
    words = cleaned.split()
    return ' '.join(words)

def count_words(text: str) -> int:
    cleaned = clean_text(text)
    return len(cleaned.split())

def most_common_words(text: str, top: int = 5) -> list[str]:
    freq = {}
    mots = clean_text(text)
    if not mots:
        return []
    
    for mot in mots.split():
        if mot in freq:
            freq[mot] += 1
        else:
            freq[mot] = 1
            
    l = list(freq.items())
    l.sort(key=lambda x: x[1], reverse=True)
    return [x[0] for x in l][:top]

def save_report(filename: str, content: str):
    num_words = count_words(content)
    top_words = most_common_words(content, 5)
    cleaned_content = clean_text(content)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"le nbr de mots : {num_words}\n")
        f.write(f"les top 5 mots : {top_words}\n")
        f.write(f"le texte netoyee : {cleaned_content}\n")