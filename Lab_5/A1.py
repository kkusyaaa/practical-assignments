
def shorten_text(text):
    while '(' in text and ')' in text:
        start = text.rfind('(')
        end = text.find(')', start)

        text = text[:start] + text[end + 1:]

    return text


text = input("Введите текст: ")

result = shorten_text(text)

print("Укороченный текст:", result)

