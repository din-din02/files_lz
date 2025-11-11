#Для создания графика
import matplotlib.pyplot as plt
#Для работы с таблицами
import pandas as pd

#Читаем данные
df = pd.read_parquet('titanic.parquet') 
#Переделываем код в csv
df.to_csv('titanic.csv', index=False) 
#Читаем csv файл
df = pd.read_csv('titanic.csv') 
#Переделываем данные в таблицу
a = df.groupby(['Pclass', 'Survived']).size().unstack(fill_value=0)

#строим гистограмму с объединенными столбцами
a.plot(kind='bar', stacked=True)

#Гистограмма
#Заголовок
plt.title('Выживаемость пассажиров Титаника') 
#Подпись осей
plt.xlabel('Класс билета') 
plt.ylabel('Количество пассажиров') 
#Подписи классов горизонтальными
plt.xticks(rotation=0)
#Цвета на гистограмме
plt.legend(['Не выжил', 'Выжил']) 
#Чтобы все поместилось
plt.tight_layout()
#Вывод графика
plt.show()