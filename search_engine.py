from pathlib import Path

final_list = []
match_start = 0
match_end = 0
result = []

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

def recherche(returned_list, word):
    word_writed = []
    for file_path in returned_list:
        if word.lower() in file_path.name.lower():
            word_writed.append(file_path)
    return word_writed

def match(file_path, word):
    match_start = file_path.name.lower().find(w.lower())
    match_end = match_start + len(w)
    return match_start, match_end

def sort_files(word_writed, word):
    return result = sorted(word_writed, key=lambda k: (k.name.lower().find(w.lower()), k.name.lower()))

def affichage(word):
    fichier = list_files()
    trouves = recherche(fichier, word)
    result = sort_files(trouves,word)
    for file_path in result:
        start, end = match(file_path, wo)
        print(f"{file_path.as_posix()}|{start}|{end}")

if __name__ == "__main__":
    affichage("TEST")