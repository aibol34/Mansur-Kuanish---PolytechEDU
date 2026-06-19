"""Generate full SQL demo seed for PolyStudy (15 teachers, 15 courses, 90 lessons, 150+ questions)."""
import re
import sys
from datetime import datetime
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "scripts"))

from werkzeug.security import generate_password_hash

from generate_demo_data import pad_lesson, wc

OUT = BASE / "data" / "demo_seed.sql"
TEACHER_PASSWORD_HASH = generate_password_hash("Teacher@2024")
NOW = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S")

# ID ranges (avoid collision with default admin id=1)
TID0 = 101
CID0 = 201
LID0 = 1001
QZID0 = 301
QNID0 = 2001


def sql_str(value: str | None) -> str:
    if value is None:
        return "NULL"
    return "'" + str(value).replace("'", "''") + "'"


def topic_body(course: str, module: str, paragraphs: list[str]) -> str:
    intro = (
        f"Модуль «{module}» курса «{course}» на платформе PolyStudy. "
        f"Материал подготовлен для студентов колледжа и университета в формате blended learning."
    )
    return pad_lesson(intro + "\n\n" + "\n\n".join(paragraphs))


def course_description(text: str, level: str) -> str:
    body = text.strip()
    while wc(body) < 150:
        body += (
            " Программа включает практические задания, самостоятельную работу и итоговую аттестацию "
            "в системе PolyStudy для демонстрации дипломного проекта."
        )
    words = body.split()
    if len(words) > 280:
        body = " ".join(words[:280])
    return f"{body}\n\nУровень сложности: {level}."


TEACHERS = [
    {"id": 101, "full_name": "Ақжол Нұрлан Серікұлы", "email": "akzhol.n@polytechedu.kz", "position": "Доцент, кафедра информатики", "specialization": "Python Programming, алгоритмдер"},
    {"id": 102, "full_name": "Бейсенова Айгуль Қайратқызы", "email": "beisenova.a@polytechedu.kz", "position": "Старший преподаватель", "specialization": "Web Development, full-stack"},
    {"id": 103, "full_name": "Жақсылық Данияр Темірланұлы", "email": "zhaksylyk.d@polytechedu.kz", "position": "Профессор", "specialization": "HTML & CSS, веб-стандарттар"},
    {"id": 104, "full_name": "Рахимов Тимур Қанатұлы", "email": "rakhimov.t@polytechedu.kz", "position": "Доцент", "specialization": "JavaScript, frontend frameworks"},
    {"id": 105, "full_name": "Досов Ерлан Қайратұлы", "email": "dosov.e@polytechedu.kz", "position": "Старший преподаватель", "specialization": "SQL Databases, аналитика"},
    {"id": 106, "full_name": "Омаров Бауыржан Серікұлы", "email": "omarov.b@polytechedu.kz", "position": "Старший преподаватель", "specialization": "Cybersecurity, OWASP"},
    {"id": 107, "full_name": "Кенжебекова Мадина Ерланқызы", "email": "kenzhebekova.m@polytechedu.kz", "position": "Доцент", "specialization": "Networking Fundamentals, TCP/IP"},
    {"id": 108, "full_name": "Сейтқали Ерназар Амангелдіұлы", "email": "seitkali.e@polytechedu.kz", "position": "Профессор", "specialization": "Artificial Intelligence, NLP"},
    {"id": 109, "full_name": "Нұртазина Айжан Болатқызы", "email": "nurtazina.a@polytechedu.kz", "position": "Профессор", "specialization": "Machine Learning, data science"},
    {"id": 110, "full_name": "Ибрагимов Амир Асланұлы", "email": "ibragimov.a@polytechedu.kz", "position": "Доцент", "specialization": "Mobile Development, Android/iOS"},
    {"id": 111, "full_name": "Жұмабек Әсем Қалиқызы", "email": "zhumabek.a@polytechedu.kz", "position": "Старший преподаватель", "specialization": "UI/UX Design, product research"},
    {"id": 112, "full_name": "Төлеубаева Аружан Максатқызы", "email": "toleubayeva.a@polytechedu.kz", "position": "Преподаватель", "specialization": "Graphic Design, брендинг"},
    {"id": 113, "full_name": "Уалиев Нұржан Болатұлы", "email": "ualiyev.n@polytechedu.kz", "position": "Старший преподаватель", "specialization": "Photography, композиция"},
    {"id": 114, "full_name": "Қасымова Гүлмира Әділқызы", "email": "kasymova.g@polytechedu.kz", "position": "Преподаватель", "specialization": "Video Editing, монтаж"},
    {"id": 115, "full_name": "Сабитова Айзада Нұрланқызы", "email": "sabitova.a@polytechedu.kz", "position": "Профессор", "specialization": "Cloud Computing, DevOps"},
]


def mod(title, desc, body, mtype, yt=None, pdf=None, video=None):
    return {"title": title, "description": desc, "content": topic_body("", title, [body]) if wc(body) < 400 else pad_lesson(body), "material_type": mtype, "youtube_url": yt, "pdf_file": pdf, "video_file": video}


def qq(text, a, b, c, d, correct):
    return {"question_text": text, "option_a": a, "option_b": b, "option_c": c, "option_d": d, "correct_answer": correct}


def build_courses():
    """15 courses x 6 modules x 10 questions."""
    specs = []

    def add(cid, tid, title, category, level, desc, passing, modules, questions, slug):
        specs.append({
            "course_id": cid, "teacher_id": tid, "title": title, "category": category,
            "level": level, "description": course_description(desc, level),
            "passing_score": passing, "slug": slug, "modules": modules, "questions": questions,
        })

    add(201, 101, "Python Programming", "Programming", "Beginner",
        "Курс Python Programming охватывает синтаксис, типы данных, управляющие конструкции, функции, "
        "работу с файлами и основы ООП. Студенты создают скрипты автоматизации и подготовительные проекты "
        "для data science и веб-разработки. Каждый модуль содержит теорию, примеры кода и практику.",
        70,
        [
            mod("Введение в Python", "История языка, установка, первая программа.", "Python создан Гвидо ван Россумом и широко применяется в веб-разработке, анализе данных, автоматизации и искусственном интеллекте. Интерпретатор выполняет код построчно, что упрощает отладку. Студент устанавливает Python 3, создаёт виртуальное окружение venv и запускает print('Hello PolyStudy'). IDE VS Code или PyCharm ускоряет разработку. Важно понимать различие между синтаксисом и семантикой, а также роль PEP 8 для читаемости кода.", "YouTube", "https://www.youtube.com/watch?v=rfscVS0vtbw"),
            mod("Переменные и типы", "int, float, str, bool, преобразования.", "Переменная — именованная ссылка на объект в памяти. Python использует динамическую типизацию: тип определяется во время выполнения. Основные типы: целые числа int, вещественные float, строки str, логический bool. Операторы арифметики и сравнения позволяют строить выражения. Функция input() считывает строку с клавиатуры, explicit cast int() преобразует её в число. Строки поддерживают slicing, методы upper(), strip(), f-strings для форматирования.", "Text"),
            mod("Условия и циклы", "if/elif/else, for, while.", "Условные конструкции направляют поток программы. Цикл for итерирует последовательности, range(n) генерирует числа. Цикл while выполняется пока условие истинно; важно избегать бесконечных циклов. Операторы break и continue управляют итерациями. Вложенные циклы применяются для таблиц и матриц. Типичные задачи: сумма чисел, поиск простых чисел, таблица умножения.", "Text"),
            mod("Функции и модули", "def, return, import, scope.", "Функция инкапсулирует повторно используемый код. Параметры могут иметь значения по умолчанию. Область видимости LEGB определяет доступ к переменным. Модули организуют код в файлы .py; import math подключает стандартную библиотеку. Docstring документирует функции. Lambda-выражения создают короткие анонимные функции.", "PDF", pdf="uploads/lessons/demo/python_functions.pdf"),
            mod("Коллекции Python", "list, dict, set, tuple.", "Список list изменяемый упорядоченный. Кортеж tuple неизменяем. Словарь dict хранит пары ключ-значение. Множество set для уникальных элементов. List comprehension [x*2 for x in data if x>0] — идиоматичный Python. Методы append, extend, keys(), items() ускоряют работу.", "Video", video="uploads/lessons/demo/python_collections.mp4"),
            mod("Файлы и обработка ошибок", "open, with, try/except, JSON.", "Контекстный менеджер with open('file.txt', encoding='utf-8') безопасно закрывает файл. JSON сериализует структуры данных для конфигураций и API. Блок try/except перехватывает FileNotFoundError, ValueError. Логирование logging предпочтительнее print в production коде.", "Text"),
        ],
        [qq("Что такое переменная в Python?", "Функция", "Контейнер для хранения данных", "Цикл", "Библиотека", "B"),
         qq("Какой тип возвращает input()?", "int", "float", "str", "bool", "C"),
         qq("for i in range(3) выполнится сколько раз?", "2", "3", "4", "0", "B"),
         qq("Ключевое слово def создаёт:", "Класс", "Функцию", "Модуль", "Цикл", "B"),
         qq("Словарь в Python:", "dict", "list", "set", "tuple", "A"),
         qq("with open(...) нужен для:", "Автозакрытия файла", "GUI", "SQL", "HTTP", "A"),
         qq("JSON модуль:", "json", "os", "sys", "math", "A"),
         qq("try/except обрабатывает:", "Исключения", "Цвета", "HTML", "CSS", "A"),
         qq("List comprehension — это:", "Компактное создание списка", "SQL запрос", "CSS grid", "DNS", "A"),
         qq("PEP 8 описывает:", "Стиль кода", "Сеть", "БД", "Фото", "A")],
        "python")

    add(202, 102, "Web Development", "Web", "Intermediate",
        "Курс Web Development изучает полный цикл создания веб-приложений: HTML, CSS, JavaScript, HTTP, "
        "клиент-сервер, REST API и основы Flask. Студенты разрабатывают адаптивный сайт и подключают backend.",
        75,
        [
            mod("Архитектура веб-приложений", "Клиент, сервер, HTTP, DNS.", "Браузер отправляет HTTP-запрос на сервер. Ответ содержит статус-код, заголовки и тело. REST API использует ресурсы и методы GET POST PUT DELETE. DNS преобразует домен в IP. HTTPS шифрует трафик TLS.", "YouTube", "https://www.youtube.com/watch?v=G3e-cpL7ofc"),
            mod("HTML5 структура", "Семантика, формы, доступность.", "Теги header nav main footer структурируют страницу. Формы input label button собирают данные. Атрибут alt обязателен для изображений. aria-label улучшает доступность.", "Text"),
            mod("CSS Flexbox и Grid", "Макеты, адаптив, media queries.", "Flexbox выравнивает элементы по одной оси. Grid создаёт двумерные сетки. Media queries @media (max-width:768px) адаптируют макет под мобильные устройства.", "Text"),
            mod("JavaScript на клиенте", "DOM, события, fetch.", "document.querySelector выбирает элемент. addEventListener обрабатывает клики. fetch('/api/data') получает JSON асинхронно.", "PDF", pdf="uploads/lessons/demo/web_js_dom.pdf"),
            mod("Flask backend", "Маршруты, шаблоны, сессии.", "Flask @app.route обрабатывает URL. Jinja2 рендерит HTML. session хранит данные пользователя. PolyStudy построен на Flask.", "Video", video="uploads/lessons/demo/web_flask_intro.mp4"),
            mod("Деплой и безопасность", "CORS, env, HTTPS.", "SECRET_KEY хранится в .env. CORS настраивает доступ API. Production использует gunicorn, не dev-сервер Flask.", "Text"),
        ],
        [qq("HTTP GET используется для:", "Чтения данных", "Удаления сервера", "Шифрования", "Печати", "A"),
         qq("REST ресурс идентифицируется:", "URL", "Цветом", "Шрифтом", "Портом USB", "A"),
         qq("Flexbox display:", "flex", "block", "inline", "none", "A"),
         qq("fetch возвращает:", "Promise", "int", "DOM", "SQL", "A"),
         qq("Flask render_template:", "HTML из шаблона", "PDF", "SQL", "Binary", "A"),
         qq("HTTPS обеспечивает:", "Шифрование", "Только скорость", "Только CSS", "Только DNS", "A"),
         qq("alt в img для:", "Accessibility", "Animation", "Audio", "Video codec", "A"),
         qq("CORS регулирует:", "Cross-origin запросы", "CPU", "RAM", "Disk", "A"),
         qq("Jinja2 цикл:", "{% for %}", "<loop>", "#for", "for:", "A"),
         qq("Status 404 означает:", "Not Found", "OK", "Created", "Server Error", "A")],
        "web")

    add(203, 103, "HTML & CSS", "Web", "Beginner",
        "Курс HTML & CSS фокусируется на вёрстке: семантический HTML, таблицы стилей, типографика, "
        "цвет, box model, позиционирование и адаптивный дизайн для landing pages.",
        65,
        [
            mod("Основы HTML", "Документ, теги, атрибуты.", "HTML описывает структуру документа. DOCTYPE html, html lang='ru', head meta charset UTF-8, body контент. Блочные и строчные элементы div span p h1-h6.", "YouTube", "https://www.youtube.com/watch?v=qz0aDgRhTkI"),
            mod("Box Model", "margin, border, padding, content.", "Каждый элемент — прямоугольная коробка. box-sizing border-box упрощает расчёт ширины. Collapsing margins в vertical flow.", "Text"),
            mod("Селекторы CSS", "class, id, pseudo-classes.", "Специфичность id > class > element. :hover :focus :nth-child. Каскад определяет итоговый стиль.", "Text"),
            mod("Типографика и цвет", "font-family, line-height, contrast.", "Читаемость зависит от line-height 1.5-1.7. WCAG контраст 4.5:1. Google Fonts Inter для PolyStudy.", "PDF", pdf="uploads/lessons/demo/htmlcss_typography.pdf"),
            mod("Flexbox layouts", "Navbar, cards, centering.", "display flex; justify-content center; align-items center; gap 1rem. flex-wrap для мобильных.", "Video", video="uploads/lessons/demo/htmlcss_flexbox.mp4"),
            mod("Адаптивная вёрстка", "Mobile-first, breakpoints.", "Mobile-first начинает с малых экранов. max-width контейнера 1200px. img max-width 100%.", "Text"),
        ],
        [qq("HTML описывает:", "Структуру", "Только цвет", "Только SQL", "Только сеть", "A"),
         qq("box-sizing border-box включает padding в:", "Ширину", "DNS", "SQL", "JSON", "A"),
         qq("class в CSS обозначается:", ".name", "#name", "*name", "@name", "A"),
         qq(":hover срабатывает при:", "Наведении", "Клике только", "Загрузке", "Печати", "A"),
         qq("Семантический тег навигации:", "nav", "div", "span", "b", "A"),
         qq("line-height влияет на:", "Межстрочный интервал", "Ширину border", "DNS", "TCP", "A"),
         qq("Media query применяется при:", "Условии экрана", "Всегда random", "Только print", "Never", "A"),
         qq("Flex direction column:", "Вертикальная ось", "Горизонталь only", "SQL", "UDP", "A"),
         qq("meta viewport нужен для:", "Mobile responsive", "Email", "PDF", "Java compile", "A"),
         qq("WCAG про:", "Accessibility", "Cloud", "Java", "Photo RAW", "A")],
        "htmlcss")

    add(204, 104, "JavaScript", "Programming", "Intermediate",
        "Курс JavaScript изучает язык браузера и Node.js: типы, функции, объекты, массивы, асинхронность, "
        "DOM, ES6+ синтаксис и основы модульной архитектуры.",
        72,
        [
            mod("Введение в JavaScript", "История, среды выполнения.", "JavaScript создан для интерактивных web-страниц. V8 в Chrome, Node.js на сервере. Console.log отладка.", "YouTube", "https://www.youtube.com/watch?v=PkZNo7MFNFg"),
            mod("Типы и операторы", "let, const, ===, truthy.", "let и const блочная область видимости. === строгое сравнение. Nullish coalescing ??.", "Text"),
            mod("Функции и стрелки", "function, =>, callback.", "Arrow functions сохраняют lexical this. Callback передаётся как аргумент. map filter reduce для массивов.", "Text"),
            mod("Объекты и JSON", "Object literals, destructuring.", "JSON.parse stringify обмен данными. Destructuring const {name}=user. Spread operator копирование.", "PDF", pdf="uploads/lessons/demo/javascript_objects.pdf"),
            mod("Асинхронность", "Promise, async/await.", "async function fetchData(){ const r=await fetch(url); return r.json(); } catch ошибки сети.", "Video", video="uploads/lessons/demo/javascript_async.mp4"),
            mod("DOM и события", "querySelector, delegation.", "Event delegation на родителе. preventDefault отмена submit. classList.toggle анимации UI.", "Text"),
        ],
        [qq("const означает:", "Константная ссылка", "Глобальную var", "SQL таблицу", "HTML тег", "A"),
         qq("=== сравнивает:", "Значение и тип", "Только ссылку", "Только HTML", "Только CSS", "A"),
         qq("Promise состояния:", "pending fulfilled rejected", "open closed", "GET POST", "RGB CMYK", "A"),
         qq("async/await упрощает:", "Асинхронный код", "SQL joins", "Photo ISO", "Video codec", "A"),
         qq("map() возвращает:", "Новый массив", "Объект DOM", "SQL row", "PDF", "A"),
         qq("JSON.stringify:", "Object to string", "String to object", "HTTP GET", "DNS", "A"),
         qq("addEventListener добавляет:", "Обработчик события", "CSS class", "SQL index", "PDF page", "A"),
         qq("Arrow function syntax:", "()=>{}", "function<=", "def:", "fn~", "A"),
         qq("fetch работает с:", "HTTP requests", "Only CSS", "Only TCP raw", "Only BIOS", "A"),
         qq("DOM — это:", "Document Object Model", "Database Object Model", "Design Only Mode", "Data Output Module", "A")],
        "javascript")

    add(205, 105, "SQL Databases", "Databases", "Beginner",
        "Курс SQL Databases охватывает реляционную модель, нормализацию, SELECT, JOIN, агрегаты, "
        "INSERT UPDATE DELETE, индексы и проектирование схем на примере PolyStudy.",
        70,
        [
            mod("Реляционная модель", "Таблицы, ключи, связи.", "Primary Key уникален. Foreign Key связывает таблицы. 1:N и N:M через junction table.", "YouTube", "https://www.youtube.com/watch?v=HXV3zeQKqGY"),
            mod("SELECT и фильтрация", "WHERE, ORDER BY, LIMIT.", "SELECT columns FROM table WHERE condition ORDER BY col DESC LIMIT 10.", "Text"),
            mod("JOIN операции", "INNER, LEFT JOIN.", "INNER JOIN только совпадения. LEFT JOIN все строки левой таблицы.", "Text"),
            mod("Агрегаты и GROUP BY", "COUNT, SUM, HAVING.", "GROUP BY группирует строки. HAVING фильтрует группы после агрегации.", "PDF", pdf="uploads/lessons/demo/sql_aggregates.pdf"),
            mod("Изменение данных", "INSERT UPDATE DELETE.", "UPDATE и DELETE всегда с WHERE. Транзакции BEGIN COMMIT ROLLBACK ACID.", "Video", video="uploads/lessons/demo/sql_dml.mp4"),
            mod("Индексы и PolyStudy schema", "CREATE INDEX, case study.", "Индекс ускоряет SELECT. PolyStudy: users, courses, lessons, quizzes, questions, progress, certificates.", "Text"),
        ],
        [qq("PRIMARY KEY:", "Уникальный идентификатор строки", "Только индекс", "Только view", "Только trigger", "A"),
         qq("INNER JOIN возвращает:", "Совпадающие строки", "Все строки обеих", "Пустой set always", "Только NULL", "A"),
         qq("COUNT(*) считает:", "Строки", "Столбцы", "Таблицы", "Индексы", "A"),
         qq("WHERE фильтрует:", "Строки до группировки", "Группы после HAVING", "Индексы", "Схему", "A"),
         qq("FOREIGN KEY обеспечивает:", "Ссылочную целостность", "Цвет UI", "Video fps", "Photo ISO", "A"),
         qq("DELETE без WHERE:", "Удалит все строки", "Безопасно", "Создаст таблицу", "Создаст index", "A"),
         qq("ACID A —:", "Atomicity", "Access", "Array", "Audio", "A"),
         qq("SQLite PolyStudy файл:", "database.db", "style.css", "app.js", "logo.png", "A"),
         qq("GROUP BY используется с:", "Агрегатными функциями", "DROP TABLE", "GRANT", "ALTER USER", "A"),
         qq("INDEX ускоряет:", "Поиск по столбцу", "Все DELETE", "Все INSERT always slow fix", "DNS lookup", "A")],
        "sql")

    add(206, 106, "Cybersecurity", "Security", "Intermediate",
        "Курс Cybersecurity изучает CIA triad, аутентификацию, криптографию, OWASP Top 10, "
        "социальную инженерию и практики защиты веб-приложений.",
        68,
        [
            mod("Основы кибербезопасности", "CIA, угрозы, риски.", "Confidentiality Integrity Availability. Risk = likelihood × impact. Defense in depth.", "YouTube", "https://www.youtube.com/watch?v=inWWhr5tnEA"),
            mod("Аутентификация и пароли", "Hash, salt, MFA.", "Werkzeug generate_password_hash в PolyStudy. MFA TOTP. Rate limiting brute force.", "Text"),
            mod("Криптография и TLS", "Symmetric, asymmetric, HTTPS.", "AES bulk encryption. RSA key exchange. TLS сертификаты CA.", "Text"),
            mod("OWASP Top 10", "Injection, XSS, CSRF.", "Parameterized queries против SQLi. Escape output против XSS. CSRF tokens в формах.", "PDF", pdf="uploads/lessons/demo/cyber_owasp.pdf"),
            mod("Сетевая безопасность", "Firewall, VPN, IDS.", "Firewall фильтрует порты. VPN шифрует туннель. IDS обнаруживает аномалии.", "Video", video="uploads/lessons/demo/cyber_network.mp4"),
            mod("Инцидент-менеджмент", "IR plan, фишинг.", "Prepare detect contain recover. Phishing training сотрудников и студентов.", "Text"),
        ],
        [qq("CIA C —:", "Confidentiality", "Control", "Cache", "Compile", "A"),
         qq("Пароли хранят:", "Hashed", "Plaintext", "Excel public", "Email body", "A"),
         qq("SQL injection защита:", "Prepared statements", "Concat strings", "DELETE ALL", "No login", "A"),
         qq("XSS — это:", "Cross-site scripting", "Extra SQL", "XML only", "XOR cipher", "A"),
         qq("HTTPS использует:", "TLS", "FTP", "Telnet", "SMTP plain", "A"),
         qq("MFA adds:", "Second factor", "More ads", "CSS files", "HTML tags", "A"),
         qq("Phishing —:", "Social engineering", "Encryption", "Routing", "Indexing", "A"),
         qq("CSRF token prevents:", "Forgery requests", "SQL speed", "Photo blur", "Video cut", "A"),
         qq("Firewall filters:", "Network traffic", "HTML tags", "Java classes", "PDF pages", "A"),
         qq("Integrity means:", "Data not tampered", "Fast network", "Low cost", "High FPS", "A")],
        "cyber")

    add(207, 107, "Networking Fundamentals", "Networking", "Advanced",
        "Курс Networking Fundamentals: OSI, TCP/IP, IP адресация, subnetting, DNS, DHCP, "
        "коммутация, маршрутизация и основы беспроводных сетей.",
        66,
        [
            mod("Модели OSI и TCP/IP", "7 уровней, инкапсуляция.", "TCP над IP. UDP без установки соединения. Порты 80 443 22.", "YouTube", "https://www.youtube.com/watch?v=qiQR5rTSshw"),
            mod("IP адресация", "IPv4, маска, CIDR.", "192.168.0.0/16 private. Subnetting делит сеть на подсети.", "Text"),
            mod("Маршрутизация", "Static, OSPF intro.", "Routing table next hop. Default gateway. traceroute path.", "Text"),
            mod("DNS и DHCP", "Имена и автоконфигурация.", "A record IP. DHCP выдаёт IP gateway DNS lease time.", "PDF", pdf="uploads/lessons/demo/net_dns_dhcp.pdf"),
            mod("Коммутация и VLAN", "Switch, 802.1Q.", "MAC table learning. VLAN сегментация broadcast domain.", "Video", video="uploads/lessons/demo/net_vlan.mp4"),
            mod("Wi-Fi и безопасность", "802.11, WPA3.", "Wireless encryption WPA3. Rogue AP awareness.", "Text"),
        ],
        [qq("TCP обеспечивает:", "Надёжную доставку", "Only speed", "Only DNS", "Only photo", "A"),
         qq("Port 443:", "HTTPS", "FTP", "Telnet", "SNMP default public", "A"),
         qq("/24 маска:", "255.255.255.0", "255.0.0.0", "128.0.0.0", "No mask", "A"),
         qq("DNS A record maps:", "Name to IP", "IP to MAC only", "User to password", "File to PDF", "A"),
         qq("Switch работает на:", "Layer 2", "Layer 7 only", "Layer 1 only", "Layer 0", "A"),
         qq("Router layer:", "3", "2", "1", "7", "A"),
         qq("UDP:", "Connectionless", "Always reliable", "Always encrypted", "Always sorted", "A"),
         qq("VLAN:", "Logical LAN segment", "Physical cable type", "Photo format", "Video codec", "A"),
         qq("DHCP DORA:", "Discover Offer Request Ack", "Delete Open Read Archive", "Data Only Route Access", "None", "A"),
         qq("Private IP example:", "192.168.1.10", "8.8.8.8", "1.1.1.1", "9.9.9.9 public", "A")],
        "networking")

    add(208, 108, "Artificial Intelligence", "AI", "Beginner",
        "Курс Artificial Intelligence: история AI, search, knowledge representation, expert systems, "
        "основы ML, neural networks intro, ethics и OpenAI интеграция PolyStudy.",
        64,
        [
            mod("Введение в AI", "Narrow vs AGI, Turing test.", "AI history Dartmouth 1956. Applications vision NLP robotics.", "YouTube", "https://www.youtube.com/watch?v=ad79nYk2keg"),
            mod("Search algorithms", "BFS, DFS, heuristic.", "State space graph search. A* heuristic admissible.", "Text"),
            mod("Knowledge representation", "Rules, ontologies.", "If-then rules expert systems. Knowledge graph entities relations.", "Text"),
            mod("ML basics for AI", "Supervised, unsupervised.", "Train test split. Features labels. Overfitting regularization.", "PDF", pdf="uploads/lessons/demo/ai_ml_basics.pdf"),
            mod("Neural networks intro", "Perceptron, backprop.", "Layers activation functions. Deep learning GPUs.", "Video", video="uploads/lessons/demo/ai_neural.mp4"),
            mod("Ethics and PolyStudy OpenAI", "Bias, quiz generation.", "Human review AI generated quizzes. API key security .env.", "Text"),
        ],
        [qq("Narrow AI:", "Task-specific", "Human-level all tasks", "No data needed", "Only hardware", "A"),
         qq("Supervised learning needs:", "Labeled data", "No examples", "Only rules", "Only GPU", "A"),
         qq("BFS uses structure:", "Queue", "Stack only", "Heap only", "Tree root only", "A"),
         qq("Overfitting:", "High train low test performance", "Perfect generalization always", "No training", "No features", "A"),
         qq("Neural network learns via:", "Weight adjustment", "DNS lookup", "HTML parsing", "CSS flex", "A"),
         qq("Turing test evaluates:", "Imitation of human dialog", "Network speed", "SQL joins", "Photo exposure", "A"),
         qq("Knowledge graph stores:", "Entities and relations", "Only pixels", "Only audio", "Only TCP packets", "A"),
         qq("AI bias often from:", "Training data", "Monitor size", "Keyboard layout", "Cable length", "A"),
         qq("PolyStudy OpenAI generates:", "Quiz questions", "Video footage", "Network cables", "Certificates paper", "A"),
         qq("Activation ReLU:", "max(0,x)", "sigmoid only", "always zero", "random", "A")],
        "ai")

    add(209, 109, "Machine Learning", "Data Science", "Advanced",
        "Курс Machine Learning: regression, classification, trees, ensembles, feature engineering, "
        "cross-validation, metrics, scikit-learn pipelines.",
        78,
        [
            mod("ML workflow", "CRISP-DM, EDA.", "Problem definition metrics data collection cleaning modeling evaluation deployment.", "YouTube", "https://www.youtube.com/watch?v=ukzFI-9rQD8"),
            mod("Linear regression", "MSE, gradient descent.", "y=wx+b loss MSE. Learning rate step size.", "Text"),
            mod("Classification", "Logistic regression, metrics.", "Accuracy precision recall F1 ROC AUC imbalanced data.", "Text"),
            mod("Decision trees and RF", "Ensembles.", "Random Forest bagging. Gradient boosting sequential correction.", "PDF", pdf="uploads/lessons/demo/ml_trees.pdf"),
            mod("Feature engineering", "Scaling, encoding.", "StandardScaler one-hot PCA.", "Video", video="uploads/lessons/demo/ml_features.mp4"),
            mod("Model deployment", "Pickle, API, monitoring.", "joblib save model Flask predict endpoint drift monitoring.", "Text"),
        ],
        [qq("MSE used in:", "Regression", "Clustering only", "Routing", "HTML", "A"),
         qq("Random Forest is:", "Ensemble of trees", "Single neuron", "SQL query", "DNS server", "A"),
         qq("k-fold CV:", "Cross-validation", "Video editing", "Photo crop", "Network VLAN", "A"),
         qq("F1 score balances:", "Precision and recall", "Train and test loss only", "CPU and RAM", "RGB and CMYK", "A"),
         qq("One-hot encoding for:", "Categorical variables", "Images raw pixels", "TCP packets", "PDF pages", "A"),
         qq("Gradient boosting builds:", "Sequential models", "One tree only", "No model", "Random guess", "A"),
         qq("Overfitting solution:", "Regularization more data", "Remove test set", "No validation", "Only train metric", "A"),
         qq("ROC AUC measures:", "Classifier ranking", "Regression MSE", "Network latency", "Photo noise", "A"),
         qq("StandardScaler:", "Feature normalization", "Label delete", "SQL drop", "HTML tag", "A"),
         qq("Logistic regression outputs:", "Probability", "Always integer class only hard", "Image pixels", "MAC address", "A")],
        "ml")

    add(210, 110, "Mobile Development", "Mobile", "Advanced",
        "Курс Mobile Development: Android Kotlin, iOS Swift overview, React Native, navigation, "
        "REST API, permissions, publishing.",
        76,
        [
            mod("Mobile ecosystem", "Native vs cross-platform.", "Android Kotlin Jetpack Compose. iOS SwiftUI. React Native JavaScript bridge.", "YouTube", "https://www.youtube.com/watch?v=VozPNrt-LfE"),
            mod("Android fundamentals", "Activity lifecycle.", "onCreate onResume onPause. Layouts XML Compose.", "Text"),
            mod("Navigation and state", "ViewModel, REST.", "Navigation graph routes. Retrofit API JSON parsing.", "Text"),
            mod("iOS overview", "SwiftUI basics.", "struct View body State ObservableObject.", "PDF", pdf="uploads/lessons/demo/mobile_ios.pdf"),
            mod("React Native", "Components FlatList.", "TouchableOpacity StyleSheet fetch API.", "Video", video="uploads/lessons/demo/mobile_rn.mp4"),
            mod("Publish and security", "Signing OWASP mobile.", "Keystore app signing runtime permissions secure storage.", "Text"),
        ],
        [qq("Kotlin primary for:", "Android", "iOS only", "Windows kernel", "Router OS", "A"),
         qq("Activity lifecycle includes:", "onCreate", "Only main", "Only SQL", "Only DNS", "A"),
         qq("ViewModel survives:", "Configuration change", "App uninstall always", "Database drop", "Network down", "A"),
         qq("React Native language:", "JavaScript", "Swift only", "Kotlin only", "SQL only", "A"),
         qq("Retrofit is:", "HTTP client", "Database", "Camera API", "GPS only", "A"),
         qq("App signing proves:", "Developer identity", "Photo quality", "SQL speed", "HTML validity", "A"),
         qq("FlatList renders:", "Scrollable lists", "Static text only", "SQL tables", "PDF pages", "A"),
         qq("SwiftUI View is:", "struct", "class only", "SQL table", "TCP packet", "A"),
         qq("Runtime permissions on:", "Dangerous sensors/storage", "All CSS", "All HTML", "All fonts", "A"),
         qq("Cross-platform benefit:", "Shared codebase", "No UI ever", "No API", "No store", "A")],
        "mobile")

    add(211, 111, "UI/UX Design", "Design", "Intermediate",
        "Курс UI/UX Design: research, personas, journey maps, wireframes, prototypes, usability testing, "
        "design systems, accessibility WCAG.",
        72,
        [
            mod("UX vs UI", "Experience and interface.", "UX research flows usability. UI visual components typography color.", "YouTube", "https://www.youtube.com/watch?v=c9WgN0ZHTuk"),
            mod("User research", "Interviews surveys personas.", "Qualitative quantitative methods. Persona fictional representative user goals pains.", "Text"),
            mod("Information architecture", "Sitemap user flows.", "PolyStudy flows login course lesson quiz certificate per role.", "Text"),
            mod("Wireframes prototypes", "Figma low to high fi.", "Clickable prototype test before development.", "PDF", pdf="uploads/lessons/demo/uiux_wireframes.pdf"),
            mod("Usability testing", "Tasks metrics SUS.", "Think aloud protocol iteration.", "Video", video="uploads/lessons/demo/uiux_testing.mp4"),
            mod("Design system", "Tokens components.", "Buttons inputs cards dark theme PolyStudy style.css consistency.", "Text"),
        ],
        [qq("UX focuses on:", "User experience", "Only server code", "Only SQL", "Only TCP", "A"),
         qq("Persona represents:", "Target user archetype", "Server persona", "Database row", "Network packet", "A"),
         qq("Wireframe shows:", "Layout structure", "Final production code", "Compiled APK", "SQL schema only", "A"),
         qq("Usability test measures:", "Task success", "CPU GHz", "RAM GB", "Disk TB", "A"),
         qq("IA means:", "Information architecture", "Internet access only", "Image API", "Input array", "A"),
         qq("WCAG addresses:", "Accessibility", "Cloud billing", "Java GC", "Photo lens", "A"),
         qq("Design tokens ensure:", "Consistency", "Random UI", "No navigation", "No color", "A"),
         qq("High-fidelity prototype:", "Interactive detailed", "Paper only", "Code deploy", "SQL only", "A"),
         qq("Think aloud protocol:", "User verbalizes thoughts", "Silent test", "No tasks", "Auto pass", "A"),
         qq("PolyStudy role UX:", "Different navigation per role", "Same page for all", "No login", "No student", "A")],
        "uiux")

    add(212, 112, "Graphic Design", "Design", "Beginner",
        "Курс Graphic Design: композиция, цвет, типографика, брендинг, Figma, mockups, "
        "визуальная коммуникация для digital и print.",
        60,
        [
            mod("Композиция", "Rule of thirds balance.", "Visual hierarchy size color contrast placement. Gestalt principles.", "Text"),
            mod("Цветовая теория", "RGB CMYK palettes.", "Complementary analogous triadic schemes. Brand palette PolyStudy cyan purple.", "Text"),
            mod("Типографика", "Fonts pairing hierarchy.", "Serif sans display. Line height kerning readability.", "PDF", pdf="uploads/lessons/demo/graphic_type.pdf"),
            mod("Figma basics", "Components auto-layout.", "Design handoff dev specs export assets.", "Video", video="uploads/lessons/demo/graphic_figma.mp4"),
            mod("Брендинг", "Logo guidelines.", "Wordmark symbol combination brand book.", "Text"),
            mod("Проект poster", "Print and digital mockup.", "Prepare diploma exhibition poster series unified style.", "Text"),
        ],
        [qq("Rule of thirds helps:", "Composition balance", "SQL joins", "TCP handshake", "Java compile", "A"),
         qq("RGB for:", "Screens", "Print ink only", "Audio", "Routing", "A"),
         qq("CMYK for:", "Print", "Screen only", "Network", "Mobile GPS", "A"),
         qq("Visual hierarchy guides:", "Eye attention", "SQL optimizer", "DNS resolver", "Java heap", "A"),
         qq("Sans-serif fonts feel:", "Modern clean", "Ancient only", "Illegal", "Network", "A"),
         qq("Figma component:", "Reusable UI element", "SQL table", "TCP segment", "PDF layer", "A"),
         qq("Brand palette:", "Consistent colors", "Random each page", "No logo", "No text", "A"),
         qq("Kerning adjusts:", "Letter spacing", "Line height only", "Page margin", "Video fps", "A"),
         qq("Gestalt proximity:", "Grouped elements perceived together", "SQL join", "TCP port", "Java class", "A"),
         qq("Mockup presents:", "Design in context", "Raw SQL dump", "Network log", "Bytecode", "A")],
        "graphic")

    add(213, 113, "Photography", "Media", "Beginner",
        "Курс Photography: экспозиция, композиция, свет, жанры, RAW, Lightroom, "
        "этика и авторское право в фотографии.",
        62,
        [
            mod("Exposure triangle", "ISO aperture shutter.", "Exposure triangle controls brightness creative motion blur depth of field.", "Text"),
            mod("Composition techniques", "Leading lines framing.", "Rule of thirds golden ratio negative space perspective.", "Text"),
            mod("Lighting types", "Natural studio golden hour.", "Hard soft light modifiers reflectors diffusers.", "PDF", pdf="uploads/lessons/demo/photo_light.pdf"),
            mod("RAW and Lightroom", "Non-destructive edit.", "RAW recovery highlights shadows export sRGB web.", "Video", video="uploads/lessons/demo/photo_lightroom.mp4"),
            mod("Genres", "Portrait landscape documentary.", "Tell story ethical consent model releases.", "Text"),
            mod("Portfolio project", "Series 10 photos.", "Unified editing style captions exhibition diploma.", "Text"),
        ],
        [qq("ISO controls:", "Sensor sensitivity", "Aperture only", "Shutter only", "Lens zoom only", "A"),
         qq("Wide aperture f/1.8:", "Shallow depth of field", "Infinite depth always", "Dark photo always", "No bokeh ever", "A"),
         qq("Shutter speed fast:", "Freezes motion", "Blurs always", "Changes ISO auto only", "Zoom lens", "A"),
         qq("RAW file:", "More editing latitude", "Smaller always", "No color", "Video codec", "A"),
         qq("Golden hour light is:", "Warm soft", "Harsh noon", "Studio strobe only", "Fluorescent office", "A"),
         qq("Leading lines:", "Guide viewer eye", "ISO noise", "SQL index", "TCP window", "A"),
         qq("sRGB export for:", "Web display", "Print CMYK direct", "Raw develop only", "Audio mix", "A"),
         qq("Portrait orientation:", "Vertical frame", "Horizontal only", "Circular only", "Audio track", "A"),
         qq("Model release:", "Legal permission", "Camera setting", "Lens type", "Flash power", "A"),
         qq("Exposure compensation adjusts:", "Brightness target", "Focus distance", "Focal length", "Memory card", "A")],
        "photo")

    add(214, 114, "Video Editing", "Media", "Intermediate",
        "Курс Video Editing: pre-production, montage theory, Premiere/DaVinci, color, audio mix, export.",
        68,
        [
            mod("Pre-production", "Script storyboard shot list.", "Plan scenes coverage B-roll schedule budget.", "Text"),
            mod("Montage theory", "Continuity pacing J-cut.", "180 rule eyeline match rhythm music sync.", "Text"),
            mod("Editing software", "Timeline cuts titles.", "Premiere DaVinci proxy workflow transitions.", "YouTube", "https://www.youtube.com/watch?v=HlsjY-miFtI"),
            mod("Color grading", "Correction then look.", "LUT exposure white balance consistent series.", "PDF", pdf="uploads/lessons/demo/video_color.pdf"),
            mod("Audio mix", "Levels dialogue music.", "Normalize dialogue -14 LUFS streaming noise reduction.", "Video", video="uploads/lessons/demo/video_audio.mp4"),
            mod("Export delivery", "H.264 YouTube settings.", "1080p bitrate thumbnail SEO metadata.", "Text"),
        ],
        [qq("180 degree rule:", "Spatial continuity", "Color grade only", "Export codec only", "Script font", "A"),
         qq("B-roll is:", "Supplemental footage", "Main dialogue only", "Credits only", "Audio only track", "A"),
         qq("J-cut means:", "Audio leads video cut", "Video leads audio only", "Jump glitch", "Black frame", "A"),
         qq("Proxy editing helps:", "Performance with heavy media", "Final export quality max", "SQL speed", "DNS", "A"),
         qq("H.264 common for:", "Delivery codec", "Raw photo", "Vector logo only", "Font file", "A"),
         qq("Storyboard:", "Visual plan shots", "Final color grade", "Legal contract", "Hosting DNS", "A"),
         qq("LUT applies:", "Color look", "Lens mount", "Mic type", "Tripod height", "A"),
         qq("Dialogue priority:", "Clear intelligibility", "Music loudest always", "Mute all", "Random", "A"),
         qq("Shot list documents:", "Planned shots angles", "Random filming", "Only audio", "Only text essay", "A"),
         qq("YouTube export often:", "MP4 H.264", "RAW CR2", "SVG", "TTF", "A")],
        "video")

    add(215, 115, "Cloud Computing", "Cloud", "Advanced",
        "Курс Cloud Computing: IaaS PaaS SaaS, AWS/Azure/GCP overview, VPC, Docker, Kubernetes, CI/CD, IaC.",
        80,
        [
            mod("Cloud service models", "IaaS PaaS SaaS.", "EC2 VMs S3 object storage RDS managed DB SaaS Gmail.", "YouTube", "https://www.youtube.com/watch?v=18ECWRtl2KA"),
            mod("Compute and storage", "VM sizing S3 lifecycle.", "Auto scaling groups object lifecycle policies.", "Text"),
            mod("VPC networking", "Subnets security groups ALB.", "Public private subnets NAT load balancer health checks.", "Text"),
            mod("Docker containers", "Images Dockerfile compose.", "Containerize Flask gunicorn not dev server.", "PDF", pdf="uploads/lessons/demo/cloud_docker.pdf"),
            mod("Kubernetes intro", "Pods services deployments.", "Orchestration self-healing scale out.", "Video", video="uploads/lessons/demo/cloud_k8s.mp4"),
            mod("DevOps CI/CD", "GitHub Actions Terraform.", "Pipeline test build deploy IaC state monitoring billing alerts.", "Text"),
        ],
        [qq("IaaS provides:", "Virtual infrastructure", "Only email SaaS", "Only IDE local", "Only DNS", "A"),
         qq("S3 is:", "Object storage", "Relational DB", "Load balancer", "VPN client", "A"),
         qq("Docker packages:", "App with dependencies", "Only HTML", "Only CSS", "Only DNS", "A"),
         qq("Kubernetes orchestrates:", "Containers", "Paper documents", "Photo prints", "Audio cassettes", "A"),
         qq("VPC is:", "Virtual private cloud network", "Video codec", "Version control", "Visual palette", "A"),
         qq("SaaS example:", "Google Docs online", "Raw EC2 only", "Custom kernel dev", "Copper cable", "A"),
         qq("CI/CD automates:", "Build test deploy", "Only graphic design", "Only photo shoot", "Only manual SQL", "A"),
         qq("Security group acts as:", "Virtual firewall", "User group email", "Git branch", "CSS class", "A"),
         qq("Terraform is:", "Infrastructure as Code", "ML framework", "Photo editor", "Video camera", "A"),
         qq("Production Flask should use:", "gunicorn/uWSGI", "Flask dev server only", "No process", "FTP", "A")],
        "cloud")

    # Fix module content to include course title in topic_body
    titles = {s["course_id"]: s["title"] for s in specs}
    for s in specs:
        for m in s["modules"]:
            if wc(m["content"]) >= 400:
                continue
            m["content"] = topic_body(s["title"], m["title"], [m["content"]])

    return specs


def lesson_row(lid, cid, order, m):
    yt = sql_str(m.get("youtube_url"))
    pdf = sql_str(m.get("pdf_file"))
    vid = sql_str(m.get("video_file"))
    vd = sql_str(m.get("video_description") or m.get("description"))
    return (
        f"INSERT INTO lessons (id, course_id, title, description, content, pdf_file, video_file, "
        f"youtube_url, video_description, lesson_order) VALUES "
        f"({lid}, {cid}, {sql_str(m['title'])}, {sql_str(m['description'])}, {sql_str(m['content'])}, "
        f"{pdf}, {vid}, {yt}, {vd}, {order});"
    )


def generate_sql():
    courses = build_courses()
    lines = [
        "-- =============================================================================",
        "-- PolyStudy — полный демонстрационный набор данных",
        "-- 15 преподавателей | 15 курсов | 90 модулей | 15 тестов (quizzes) | 150 вопросов",
        "--",
        "-- Соответствие схеме PolyStudy:",
        "--   tests  -> таблица quizzes",
        "--   answers -> колонки option_a/b/c/d и correct_answer в таблице questions",
        "--",
        "-- Пароль всех демо-преподавателей: Teacher@2024",
        f"-- Сгенерировано: {NOW} UTC",
        "-- =============================================================================",
        "",
        "PRAGMA foreign_keys = OFF;",
        "",
        "-- Очистка предыдущих демо-данных (диапазоны ID)",
        "DELETE FROM questions WHERE id BETWEEN 2001 AND 2150;",
        "DELETE FROM quizzes WHERE id BETWEEN 301 AND 315;",
        "DELETE FROM lessons WHERE id BETWEEN 1001 AND 1090;",
        "DELETE FROM courses WHERE id BETWEEN 201 AND 215;",
        "DELETE FROM users WHERE id BETWEEN 101 AND 115;",
        "",
        "-- -----------------------------------------------------------------------------",
        "-- USERS (15 преподавателей)",
        "-- -----------------------------------------------------------------------------",
    ]

    for t in TEACHERS:
        lines.append(
            f"INSERT INTO users (id, full_name, email, password, role, group_name, is_blocked, is_approved, status, last_activity, created_at) VALUES "
            f"({t['id']}, {sql_str(t['full_name'])}, {sql_str(t['email'])}, {sql_str(TEACHER_PASSWORD_HASH)}, "
            f"'teacher', NULL, 0, 1, 'active', {sql_str(NOW)}, {sql_str(NOW)});"
        )

    lines += ["", "-- -----------------------------------------------------------------------------", "-- COURSES (15 курсов)", "-- -----------------------------------------------------------------------------"]
    for c in courses:
        lines.append(
            f"INSERT INTO courses (id, title, description, cover_image, teacher_id, category, created_at) VALUES "
            f"({c['course_id']}, {sql_str(c['title'])}, {sql_str(c['description'])}, NULL, {c['teacher_id']}, "
            f"{sql_str(c['category'])}, {sql_str(NOW)});"
        )

    lines += ["", "-- -----------------------------------------------------------------------------", "-- LESSONS / MODULES (90 модулей)", "-- -----------------------------------------------------------------------------"]
    lid = LID0
    for c in courses:
        for idx, m in enumerate(c["modules"], start=1):
            lines.append(lesson_row(lid, c["course_id"], idx, m))
            lid += 1

    lines += ["", "-- -----------------------------------------------------------------------------", "-- TESTS -> QUIZZES (15 итоговых тестов)", "-- -----------------------------------------------------------------------------"]
    for i, c in enumerate(courses):
        qzid = QZID0 + i
        qcount = len(c["questions"])
        title = f"Итоговый тест — {c['title']}"
        lines.append(
            f"INSERT INTO quizzes (id, course_id, title, passing_score, question_count) VALUES "
            f"({qzid}, {c['course_id']}, {sql_str(title)}, {c['passing_score']}, {qcount});"
        )

    lines += [
        "",
        "-- -----------------------------------------------------------------------------",
        "-- QUESTIONS + ANSWERS (150 вопросов; варианты A-D и correct_answer)",
        "-- -----------------------------------------------------------------------------",
    ]
    qnid = QNID0
    for i, c in enumerate(courses):
        qzid = QZID0 + i
        for q in c["questions"]:
            lines.append(
                f"INSERT INTO questions (id, quiz_id, question_text, option_a, option_b, option_c, option_d, correct_answer) VALUES "
                f"({qnid}, {qzid}, {sql_str(q['question_text'])}, {sql_str(q['option_a'])}, {sql_str(q['option_b'])}, "
                f"{sql_str(q['option_c'])}, {sql_str(q['option_d'])}, {sql_str(q['correct_answer'])});"
            )
            qnid += 1

    lines += ["", "PRAGMA foreign_keys = ON;", ""]
    return "\n".join(lines), courses


def main():
    sql, courses = generate_sql()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(sql, encoding="utf-8")

    lesson_count = sum(len(c["modules"]) for c in courses)
    question_count = sum(len(c["questions"]) for c in courses)
    yt_courses = sum(1 for c in courses if any(m.get("youtube_url") for m in c["modules"]))

    print(f"Written: {OUT}")
    print(f"Teachers: {len(TEACHERS)}")
    print(f"Courses: {len(courses)}")
    print(f"Lessons: {lesson_count}")
    print(f"Quizzes: {len(courses)}")
    print(f"Questions: {question_count}")
    print(f"Courses with YouTube: {yt_courses}")
    print(f"File size: {OUT.stat().st_size / 1024:.1f} KB")


if __name__ == "__main__":
    main()
