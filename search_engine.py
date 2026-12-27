from pathlib import Path
from bs4 import BeautifulSoup

def list_files():
    returned_list = []
    for p in Path("documents").iterdir():
        if p.is_dir():
            for dos in p.iterdir():
                if dos.is_file():
                    returned_list.append(dos)
        elif p.is_file():
            returned_list.append(p)
    return returned_list

def search_files(returned_list, word):
    word_writed = []
    for file_path in returned_list:
        if word.lower() in file_path.name.lower():
            word_writed.append(file_path)
    return word_writed

def search_in_txt(file_path, word):
    results = []
    word_lower = word.lower()
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        for line_num, line in enumerate(f, start=1):
            line_lower = line.lower()
            start = line_lower.find(word_lower)
            if start != -1:
                end = start + len(word)
                extrait = line.strip().replace("|", " ")
                results.append(f"{file_path.as_posix()}|{start}|{end}|L{line_num}|{extrait}")
    return results

def search_in_html(file_path, word):
    result = []
    word_lower = word.lower()
    with open(file_path, "r", encoding="utf-8", errors="ignore") as s:
        html_doc = s.read()
        soup = BeautifulSoup(html_doc, "html.parser")
        for tag in soup.find_all(string=True): 
            line_num = tag.parent.sourceline
            extrait = tag.strip().replace("|", " ")
            start = extrait.lower().find(word_lower)
            if start != -1:
                end = start + len(word)
                result.append(f"{file_path.as_posix()}|{start}|{end}|L{line_num}|{extrait}")
    return result

def sort_files(word_writed, word):
    result = []
    result = sorted(word_writed, key=lambda k: (k.name.lower().find(word.lower()), k.name.lower()))
    return result

def search(word):
    fichier = list_files()
    trouves = search_files(fichier, word)
    tries = sort_files(trouves,word)
    lines = []
    for file_path in tries:
        start = file_path.name.lower().find(word.lower())
        end = start + len(word)
        lines.append(f"{file_path.as_posix()}|{start}|{end}")
    for file_path in fichier:
        if file_path.suffix.lower() == ".txt":
            lines.extend(search_in_txt(file_path, word))
        elif file_path.suffix.lower()== ".html":
            lines.extend(search_in_html(file_path, word))
    if not lines:
        return "Aucun résultat"
    else:
        return "\n".join(lines)

if __name__ == "__main__":
    search("pikachu")