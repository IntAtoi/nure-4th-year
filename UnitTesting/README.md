# Unit testing: currency report

Об'єктна програма аналізує записи курсів валют у форматі НБУ (`cc`, `rate`).
Тести перевіряють вибірку, середній курс, діапазон і відсоткову зміну.
Для відсоткової зміни записи мають бути впорядковані від найстарішого до найновішого.

У цій папці виконайте:

```bash
python -m pip install -r requirements.txt
python -m pytest --cov=currency_report --cov-report=term-missing --cov-report=html
```

HTML-звіт після запуску міститься у `htmlcov/index.html`.
