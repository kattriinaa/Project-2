# TechStore UI Automation Framework

Фреймворк автоматизованого тестування інтернет-магазину
[Swag Labs](https://www.saucedemo.com/) на основі патерну **Page Object**.

**Стек:** Python 3.10+, Selenium WebDriver 4, Pytest, Allure, Docker, Jenkins / GitHub Actions.

## Структура проєкту

```text
final_project/
├── pages/                      # Page Objects
│   ├── base_page.py            # BasePage: open_url, find, click, get_text + WebDriverWait
│   ├── login_page.py           # LoginPage
│   ├── inventory_page.py       # InventoryPage: кошик, сортування
│   ├── cart_page.py            # CartPage
│   └── checkout_page.py        # CheckoutPage: форма, огляд, завершення
├── tests/                      # Тестові сценарії (без локаторів)
│   ├── test_buying_process.py  # E2E: повний цикл покупки
│   ├── test_login.py
│   ├── test_inventory.py
│   └── test_checkout.py
├── utils/
│   ├── config.py               # URL, таймаути, користувачі, очікувані тексти
│   ├── data_generator.py       # випадкові email, пароль, дані покупця
│   └── driver_factory.py       # створення Chrome / Firefox
├── reports/                    # звіти Allure (в .gitignore)
├── conftest.py                 # фікстури: драйвер, сторінки, скріншот при падінні
├── pytest.ini                  # конфігурація запуску
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
└── .github/workflows/tests.yml # CI у GitHub Actions
```

## Архітектура

- **BasePage** містить обгортки над Selenium. Кожен пошук і кожна дія
  виконуються через `WebDriverWait`, `time.sleep()` у проєкті не використовується.
- **Page Objects** зберігають локатори як атрибути класу і мають методи
  з анотаціями `@allure.step` («Користувач натискає кнопку «Увійти»»).
- **Тести** викликають лише методи сторінок, локаторів у них немає.
- **conftest.py** створює та закриває драйвер для кожного тесту. Якщо тест
  падає, до звіту Allure додаються скріншот і URL.
- **utils** містить налаштування і генерацію тестових даних.

## Тестове покриття (12 тестів)

| Модуль | Тест |
|---|---|
| E2E | Повний цикл покупки «Sauce Labs Backpack» до «Thank you for your order!» |
| Авторизація | Успішний вхід; заблокований користувач; неправильний пароль; порожній логін |
| Каталог | Лічильник кошика; видалення товару; сортування за ціною; сортування Z→A |
| Кошик / Checkout | Товар у кошику; валідація імені; розрахунок загальної суми |

## Встановлення

```bash
git clone https://github.com/<your-username>/final_project.git
cd final_project

python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

pip install -r requirements.txt
```

Потрібен встановлений Google Chrome. Драйвер Selenium Manager завантажить сам.

Для перегляду звіту потрібен **Allure CLI** (він потребує Java 8+):

```bash
# Windows (scoop)
scoop install allure
# macOS
brew install allure
# або через npm (будь-яка ОС)
npm install -g allure-commandline
```

## Запуск тестів

```bash
pytest                       # усі тести, headless Chrome
pytest --headed              # з відкритим вікном браузера
pytest --browser firefox     # у Firefox
pytest -m smoke              # лише smoke-тести
pytest tests/test_buying_process.py   # лише E2E-сценарій
pytest --count 5 tests/test_buying_process.py  # перевірка стабільності*
```

\* для `--count` встановіть `pip install pytest-repeat`.

Результати Allure автоматично зберігаються в `reports/allure-results`.

## Перегляд звіту Allure

```bash
allure serve reports/allure-results
```

Або згенерувати статичний звіт:

```bash
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

## Запуск у Docker

```bash
docker build -t techstore-tests .

# Linux / macOS
docker run --rm -v "$(pwd)/reports:/app/reports" techstore-tests
# Windows PowerShell
docker run --rm -v "${PWD}/reports:/app/reports" techstore-tests

allure serve reports/allure-results
```

## CI / CD

- **Jenkins:** `Jenkinsfile` збирає Docker-образ, перевіряє PEP8 (`flake8`),
  запускає тести й публікує звіт через Allure Jenkins Plugin.
- **GitHub Actions:** `.github/workflows/tests.yml` запускає тести при кожному
  push у `main` і зберігає `allure-results` як артефакт збірки.

## Стиль коду

```bash
flake8 .
```

## Скріншоти звіту Allure

Загальний огляд: 12 тестів, 100% успішних.

![Allure report](docs/allure-report.png)

Кроки наскрізного сценарію покупки (Behaviors):

![Allure steps](docs/allure-steps.png)
