# BIS Store + Decorator

## VIDEOEXAM

## https://youtu.be/CabENq2amnw?si=sGhDmzVny1TXYmXe


Учебный проект по дисциплине «Паттерны проектирования программного обеспечения».
К готовому Django-магазину добавлен собственный паттерн **Decorator**
(подарочная упаковка и страховка к заказу).

**Авторы доработки:** _Cали Даурен,Рахимбаев Ельдос,Малик Ильяс, SIS-2407CS_
**Преподаватель:** _Баймуратов Олимжон Абдухакимович_

## Источник

Основа проекта: https://github.com/damianolvs/Design-Patterns-in-a-Web-Application-Prototype
(автор Damian Olivas). Лицензия в исходном репозитории не указана, поэтому код
используется только в учебных целях. Всё, что относится к паттерну Decorator
(см. ниже), добавлено мной.

## Что делает сайт

Небольшой интернет-магазин компьютерной периферии: каталог из 6 товаров, корзина,
выбор доставки, дополнительные услуги и оформление заказа. Оплаты и регистрации нет,
база данных не используется: всё хранится в памяти.

## Паттерны

| Паттерн | Вид | Где | Автор |
|---|---|---|---|
| MVT | архитектурный | `store/models.py`, `store/views.py`, `store/templates/` | исходный проект |
| Singleton | порождающий | `store/patterns/store_state.py` | исходный проект |
| Strategy | поведенческий | `store/patterns/shipping.py` | исходный проект |
| **Decorator** | структурный | `store/patterns/extras.py` | **добавлен мной** |

## Что добавлено мной

- `store/patterns/extras.py`: новый файл с паттерном Decorator.
- `store/models.py`: подключение декораторов к расчёту итоговой суммы.
- `store/views.py`, `store/urls.py`: обработчик `toggle_extra`, который включает и выключает услугу.
- `store/templates/store/partials/app.html`: блок **Extras** и строки услуг в сумме и в чеке.
- `store/patterns/store_state.py`: поле `selected_extras`.
- `store/tests.py`: тест `DecoratorTests`.

## Как работало до и после

**До:** итог заказа = товары + налог 16% + доставка. Дополнительных услуг нет.

**После:** можно включить **Gift wrap** (+50) и **Insurance** (2% от стоимости товаров).

| Пример: 1 клавиатура, обычная доставка | Итого |
|---|---|
| До (без услуг) | 1610.70 |
| Gift wrap + Insurance | 1686.50 |

Подробности: [docs/BEFORE_AFTER.md](docs/BEFORE_AFTER.md).

## Запуск (macOS / Linux)

Нужны Python 3.10+ и интернет для установки Django.

```bash
git clone <URL-репозитория>
cd <папка-репозитория>
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py runserver
```

Откройте http://127.0.0.1:8000. В Windows вместо `source .venv/bin/activate`
используйте `.venv\Scripts\activate`.

Тесты: `python manage.py test` (21 тест).

## Документация

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md): структура проекта и описание каждого паттерна.
- [docs/BEFORE_AFTER.md](docs/BEFORE_AFTER.md): сравнение «до» и «после».
- [docs/DEFENSE_QA.md](docs/DEFENSE_QA.md): вопросы и ответы для защиты.
