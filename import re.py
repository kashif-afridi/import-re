import re

# Problem 1: Extract year, month, and date from URL
def extract_date(url):
    match = re.search(r'/(\d{4})/(\d{2})/(\d{2})/', url)
    return match.groups() if match else None

url = "https://www.washingtonpost.com/news/football-insider/wp/2016/09/02/odell-beckhams-fame-rests-on-one-stupid-little-ball-josh-norman-tells-author/"
year, month, day = extract_date(url)
print(f"Year: {year}, Month: {month}, Day: {day}")


# Problem 2: Find all words starting with 'a' or 'e'
def find_words(text):
    return re.findall(r'\b[ae]\w*', text, re.IGNORECASE)

text = "The following example creates an ArrayList with a capacity of 50 elements. Four elements are then added to the ArrayList and the ArrayList is trimmed accordingly."
words = find_words(text)
print(f"Words starting with 'a' or 'e': {words}")