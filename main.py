import pandas as pd

movies = {
    "Название": ["Inception", "Titanic", "Avatar", "Interstellar",
                 "Joker", "Matrix", "Gladiator", "Avengers"],
    
    "Жанр": ["Sci-Fi", "Drama", "Sci-Fi", "Sci-Fi",
             "Drama", "Sci-Fi", "Action", "Action"],
    
    "Год": [2010, 1997, 2009, 2014,
            2019, 1999, 2000, 2012],
    
    "Рейтинг": [8.8, 7.9, 7.8, 8.6,
                 8.4, 8.7, 8.5, 8.0],
    
    "Сборы": [829, 2200, 2920, 701,
              1074, 467, 503, 1519]
}

df = pd.DataFrame(movies)

print("Исходная таблица:")
print(df)

# Выводы
# Самые высокие рейтинги имеют фильмы «Inception» и «Matrix».
# Жанр Sci-Fi встречается чаще других.
# Самые большие сборы у фильма «Avatar».
# Средний рейтинг фильмов составляет больше 8 баллов.
# Фильмы жанра Action и Sci-Fi собирают больше денег в прокате.