from pathlib import Path
from bs4 import BeautifulSoup
from pypdf import PdfReader
import openpyxl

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

def make_excerpt(text, start, end, radius=40):
    left = max(0, start - radius)
    right = min(len(text), end + radius)
    extrait = text[left:right]
    if left > 0:
        extrait = "..." + extrait
        new_start = (start - left) + 3
    else:
        new_start = start - left
    if right < len(text):
        extrait = extrait + "..."
    new_end = new_start + (end - start)
    return new_start, new_end, extrait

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
                new_start, new_end, short_extrait = make_excerpt(extrait, start, end)
                results.append(f"{file_path.as_posix()}|{new_start}|{new_end}|L{line_num}|{short_extrait}")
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
                new_start, new_end, short_extrait = make_excerpt(extrait, start, end)
                result.append(f"{file_path.as_posix()}|{new_start}|{new_end}|L{line_num}|{short_extrait}")
    return result

def search_in_pdf(file_path, word):
    result = []
    word_lower = word.lower()
    reader = PdfReader(file_path)
    for pages_num, page in enumerate(reader.pages, start=1):
        text = page.extract_text() or ""
        for line_num, line in enumerate(text.splitlines(), start=1):
            extrait = line.strip().replace("|", " ")
            start = extrait.lower().find(word_lower)
            if start != -1:
                end = start + len(word)
                new_start, new_end, short_extrait = make_excerpt(extrait, start, end)
                result.append(
                    f"{file_path.as_posix()}|{new_start}|{new_end}|Page{pages_num}|L{line_num}|{short_extrait}"
                )
    return result

def search_in_xlsx(file_path, word):
    result = []
    word_lower = word.lower()
    wb = openpyxl.load_workbook(file_path, data_only=True)
    for sheet_name in wb.sheetnames:
        sheet = wb[sheet_name]
        for row in sheet.iter_rows():
            for cell in row:
                if cell.value is not None:
                    extrait = str(cell.value).strip().replace("|", " ")
                    start = extrait.lower().find(word_lower)
                    if start != -1:
                        end = start + len(word)
                        new_start, new_end, short_extrait = make_excerpt(extrait, start, end)
                        result.append(
                            f"{file_path.as_posix()}|{new_start}|{new_end}|{sheet_name}|{cell.coordinate}|{short_extrait}"
                        )
    return result

def sort_files(word_writed, word):
    result = []
    result = sorted(word_writed, key=lambda k: (k.name.lower().find(word.lower()), k.name.lower()))
    return result

def search(word, max_results=20):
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
        elif file_path.suffix.lower() == ".pdf":
            lines.extend(search_in_pdf(file_path, word))
        elif file_path.suffix.lower() == ".xlsx":
            lines.extend(search_in_xlsx(file_path, word))
    if not lines:
        return "Aucun résultat"
    total = len(lines)
    if total > max_results:
        lines = lines[:max_results]
        lines.append(f"... ({total - max_results} autre(s) résultat(s) masqué(s))")
    return "\n".join(lines)

if __name__ == "__main__":
    search("pikachu")