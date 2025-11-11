#Для работы с документом
import docx
#Для автоматического подсчета элементов
from collections import Counter
#Для таблицы визуальной
import matplotlib.pyplot as plt

#Чтение документа
lion = docx.Document('lion.docx')
#Файл для вывода таблицы
doc=docx.Document()
#Пустой лист для добавления текста
text = []
#Все элементы (строчные буквы) для фильтрации
letters = ['а', 'б', 'в', 'г', 'д', 'е', 'ё', 'ж', 'з', 'и', 'й', 'к', 'л', 'м', 'н', 'о', 'п', 'р', 'с', 'т', 'у', 'ф', 'х', 'ц',
            'ч', 'ш', 'щ', 'ь', 'ы', 'ъ', 'э', 'ю', 'я']
#Создание таблицы с одной строкой и тремя колонками
table = doc.add_table(rows = 1, cols = 3) 
#Стиль таблицы
table.style = 'Table Grid'

#Заголовки таблицы
hdr_cells = table.rows[0].cells
hdr_cells[0].text = 'Слово' 
hdr_cells[1].text = 'Частота встречи, раз'
hdr_cells[2].text = 'Частота встречи, %'

#Извлекаем текст из документа и объединяем все абзацы в одно, разделяя переносами строк
text='\n'.join([paragraph.text
for paragraph in lion.paragraphs])
#Приводим к нижнему регистру
text_lower= text.lower() 
#Разбиваем на отдельные слова
words=text_lower.split()

#Фильтруем слова, удаляем знаки препинания
filtered_words = [
    word.strip(" ,.!?()[]{}'\"-_@")  
    #Проходим по всем словам из списка
    for word in words 
    #проверяем длину слова и все буквы, чтобы они входили в список допускаемых
    if len(word) > 0 and all(char in letters for char in word.strip(" ,.!?()[]{}'\"-_@")) 
]

#считаем частоту уникальных слов
word_counts = Counter(filtered_words)

#создаем переменную с количеством слов
total_words = len(filtered_words)

#Заполняем таблицу данными
for word, count in word_counts.items(): 
    #Переменная которая создает частоту в процентах
    procent = (count / total_words) * 100 
    #создаем новую строчку
    new_row = table.add_row() 
    #заполняем первую ячейку
    new_row.cells[0].text = word 
    #вторую ячейку
    new_row.cells[1].text = str(count)
    #третью ячейку 
    new_row.cells[2].text = str(procent) 

#сохраняем файл с таблицей
doc.save('table.docx') 
#фильтруем текст, оставляем только маленькие русские строчные буквы
filtered_text = ''.join(filter(lambda x: 'а' <= x <= 'я', text.lower()))

#считаем количество каждой буквы
letter_counts = Counter(filtered_text)

#сортируем буквы по алфавиту
sorted_letters = sorted(letter_counts.keys())
sorted_counts = [letter_counts[letter] for letter in sorted_letters]

#создание гистограммы
#задаем размер графика
plt.figure(figsize=(12, 6))
#строим столбчатую гистограмму
plt.bar(sorted_letters, sorted_counts, color='skyblue')
#Подписи осей
plt.xlabel('Буквы')
plt.ylabel('Количество')
#Заголовок
plt.title('Количество строчных русских букв в тексте')
#Для удобства чтения значений
plt.grid(axis='y')

# Чтобы все поместились
plt.tight_layout()
# Отображаем график
plt.show()