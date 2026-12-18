# RAG-course-stepik

Практика для курса https://stepik.org/course/291085. В частности, 1.6 Практическое задание 1, "словоформенный RAG".

## Подготовка

Установка зависимостей:
```bash
uv sync
```

## Как запустить

Запуск с тестовым
```bash
uv run rag-course-stepik -k 2 --query "Почему спасатели не могут приблизиться к семи молодым Ки-Лир, впавшим в кататонию в заброшенной шахте?"
```

## Заимствования

Примечение: код и данные для практики по RAG взяты из репозитория https://github.com/Dominion-Academy/RAG-Complete-Guide.git, исключительно в учебных целях.

Стоп-слова для русского взяты отсюда: https://github.com/xiamx/node-nltk-stopwords/blob/master/data/stopwords/russian
