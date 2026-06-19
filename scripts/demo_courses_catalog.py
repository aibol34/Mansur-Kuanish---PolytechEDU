"""Course catalog definitions for demo_data.json generation."""
from generate_demo_data import course_desc, lesson, q, topic_body


def web_dev_course():
    return {
        "title": "Веб әзірлеу",
        "teacher": "beisenova.a@polytechedu.kz",
        "category": "Веб-технологии",
        "level": "Intermediate",
        "description": course_desc(
            "Курс «Веб әзірлеу» студенттерге заманауи веб-сайттар мен веб-қосымшаларды құру негіздерін үйретеді. "
            "HTML5 семантикасы, CSS3 макеттер, JavaScript интерактивтілік, клиент-сервер архитектурасы және Flask/React "
            "бастапқы деңгейде қарастырылады. Студенттер responsive дизайн, accessibility және performance принциптерін "
            "меңгереді. Практикада landing page, форма валидациясы және REST API клиенті жобалары орындалады. "
            "Курс PolyStudy платформасында модульдік форматта ұсынылып, әр модуль текст, PDF, видео немесе YouTube "
            "материалдарын қамтиды. Итоговый тест веб-технологиялар бойынша білімді тексереді."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=G3e-cpL7ofc",
        "passing_score": 75,
        "modules": [
            lesson("HTML5 семантикасы", "Структура документа и теги header, nav, main, footer.",
                   topic_body("Веб әзірлеу", "HTML5 семантикасы", [
                       "HTML (HyperText Markup Language) — веб-беттердің каркасы. HTML5 семантикалық тегтер мазмұнды мағыналы бөлуге мүмкіндік береді: header сайт басы, nav навигация, main негізгі контент, article мақала, section бөлім, aside боковая панель, footer подвал.",
                       "DOCTYPE html және lang атрибуты SEO және accessibility үшін маңызды. Meta charset UTF-8 кириллица мен қазақ тілін дұрыс көрсетуге міндетті. Viewport meta tag мобильді responsive үшін: width=device-width, initial-scale=1.",
                       "Ссылкалар a href, изображения img alt (альтернатив мәтін screen reader үшін), списки ul/ol/li, таблицы table thead tbody tr td. Формалар form input label button — label for id байланысы критикалық.",
                       "Валидация W3C Validator HTML қателерін табуға көмектеседі. Семантика SEO-ға да ықпал етеді: search engine мазмұн иерархиясын түсінеді.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=G3e-cpL7ofc"),
            lesson("CSS3 макеттер: Flexbox", "Выравнивание, gap, flex-direction и адаптив.",
                   topic_body("Веб әзірлеу", "CSS3 Flexbox", [
                       "CSS (Cascading Style Sheets) HTML элементтерinin көрінісін басқарады. Flexbox бір ось бойыша layout — display: flex контейнерге. flex-direction row/column, justify-content главная ось, align-items poperechnaya ось.",
                       "gap property элементтер arası бос орын. flex-wrap wrap мобильде 줄 тасу. flex-grow, flex-shrink, flex-basis item өлшемін икемді басқарады.",
                       "Практика: navbar, card grid, centering (justify + align center). Media queries @media (max-width: 768px) breakpoint-тер арқылы mobile-first дизайн.",
                       "CSS variables --primary-color: #06b6d4; root деңгейinde, var() пайдалану. BEM naming block__element--modifier код ұйымдастыру.",
                   ]), "Text"),
            lesson("CSS Grid және responsive", "Grid-template, areas және mobile-first.",
                   topic_body("Веб әзірлеу", "CSS Grid", [
                       "CSS Grid екі өлшемді тор: display grid, grid-template-columns repeat(3, 1fr), grid-gap. grid-template-areas named regions — dashboard layout.",
                       "fr fractional unit бос орынды пропорционал бөлу. minmax(200px, 1fr) responsive columns. Grid vs Flexbox: grid page layout, flex components.",
                       "Responsive images max-width 100%, object-fit cover. Container queries заманауи подход component-level adaptation.",
                       "Dark theme prefers-color-scheme media feature. PolyStudy UI dark glassmorphism мысалы студенттерге заманауи дизайн стандартын көрсетеді.",
                   ]), "PDF"),
            lesson("JavaScript DOM және events", "querySelector, addEventListener, формалар.",
                   topic_body("Веб әзірлеу", "JavaScript DOM", [
                       "JavaScript браузерде интерактивтілік қосады. DOM Document Object Model — HTML дерево. document.querySelector('.btn') элемент таңдау.",
                       "Events: click, submit, input, keydown. addEventListener('click', handler) — handler function. event.preventDefault() форма default reload тоқтату.",
                       "DOM manipulation: textContent, innerHTML (XSS қауіп — sanitize!), classList.add/remove/toggle, createElement appendChild.",
                       "Fetch API асинхрон деректер: fetch('/api/courses').then(r=>r.json()). Async/await заманауи синтаксис. JSON REST backend Flask-пен интеграция.",
                   ]), "Video"),
            lesson("Flask backend негіздері", "Routes, templates, static files.",
                   topic_body("Веб әзірлеу", "Flask backend", [
                       "Flask — Python microframework. @app.route('/') def index(): return render_template('index.html'). Jinja2 templates {% for %}, {{ variable }}.",
                       "Static files url_for('static', filename='css/style.css'). POST form request.form.get('email'). Session login state. Blueprints large apps modularization.",
                       "REST principles GET read, POST create, PUT update, DELETE. HTTP status codes 200, 201, 400, 401, 404, 500. CORS cross-origin API.",
                       "Security: CSRF token forms, password hashing werkzeug, never expose SECRET_KEY. PolyStudy app.py мысалы diploma project architecture.",
                   ]), "Text"),
            lesson("Жоба: студент портфолио сайты", "Full-stack mini project deployment.",
                   topic_body("Веб әзірлеу", "Портфолио жобасы", [
                       "Қорытынды жоба: 3-5 бет portfolio — home, about, projects, contact. Responsive navbar, dark theme, contact form validation JS.",
                       "GitHub Pages немесе локаль Flask deploy. Lighthouse audit performance accessibility SEO. README project documentation.",
                       "Code review checklist: semantic HTML, alt texts, mobile test, no inline styles abuse. Presentation 10 minutes demo.",
                       "Келесі қадам: React/Vue SPA, TypeScript, Next.js SSR. Бұл курс full-stack базасын береді.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=1Rs2ND1ryYc"),
        ],
        "test_questions": [
            q("HTML5 семантикалық main тег не үшін?", "Стили", "Негізгі контент", "Скрипт", "Мета", "B"),
            q("CSS Flexbox display:", "block", "flex", "grid", "inline", "B"),
            q("justify-content не басқарады?", "Поперечная ось", "Главная ось", "Шрифт", "Цвет", "B"),
            q("querySelector не қайтарады?", "Array", "Бір элемент", "String", "Number", "B"),
            q("preventDefault() не істейді?", "Default әрекетті тоқтатады", "Элементті жояды", "Fetch шақырады", "CSS қосады", "A"),
            q("Flask route декораторы:", "@app.route", "@route.app", "@flask.url", "@template", "A"),
            q("REST GET не үшін?", "Жою", "Оқу", "Жаңарту", "Логин", "B"),
            q("alt атрибут img не үшін?", "SEO only", "Accessibility", "Animation", "Link", "B"),
            q("Grid display:", "flex", "grid", "table", "block", "B"),
            q("UTF-8 meta не үшін?", "Кодировка", "Цвет", "Layout", "JS", "A"),
            q("Jinja2 цикл:", "{% for %}", "<for>", "{{ loop }}", "#for", "A"),
            q("HTTPS не береді?", "Жылдамдық", "Шифрление", "HTML", "CSS", "B"),
        ],
    }


def database_course():
    return {
        "title": "Деректер қоры",
        "teacher": "zhaksylyk.d@polytechedu.kz",
        "category": "Деректер қоры",
        "level": "Intermediate",
        "description": course_desc(
            "Курс «Деректер қоры» реляциялық ДБMS негіздерін, ER-модельдеуді, нормализацияны, SQL сұраныстарын және "
            "администрирлеуді қамтиды. Студенттер PostgreSQL/MySQL/SQLite практикasında кестелер құру, индекстер, "
            "транзакциялар және backup стратегияларын үйренеді. PolyStudy жобасы SQLite + SQLAlchemy ORM мысалы "
            "ретінде платформа архитектурасы талқыланады. Курс университет IT бағдарламасының обязательный компоненті "
            "ретінде диплом демосына арналған."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=ztHopE5Wnpc",
        "passing_score": 72,
        "modules": [
            lesson("Реляциялық модель", "Таблицы, ключи, связи 1:N и N:M.",
                   topic_body("Деректер қоры", "Реляциялық модель", [
                       "Реляциялық ДБ — деректер кестелер (relations) түрinde сақталады. Әр кестеде бағандар (attributes) және жолдар (tuples/rows). Primary Key (PK) бірегей идентификатор.",
                       "Foreign Key (FK) кестелер arası байланыс. 1:N — бір студент көп курс progress. N:M junction table: students_courses(student_id, course_id).",
                       "ER-диаграмма Entity-Relationship модельдеу: сущность User, Course, Lesson, Quiz. Cardinality min/max constraints.",
                       "NULL — белгісіз мән. Constraints NOT NULL, UNIQUE, CHECK, DEFAULT. Schema design diploma PolyStudy models.py.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=ztHopE5Wnpc"),
            lesson("Нормализация 1NF–3NF", "Устранение избыточности и аномалий.",
                   topic_body("Деректер қоры", "Нормализация", [
                       "1NF — атомарные значения, нет повторяющихся групп. 2NF — нет частичной зависимости от составного PK. 3NF — нет транзитивной зависимости неключевых атрибутов от PK.",
                       "Denormalization иногда для performance — осознанный trade-off. Anomalies: insert, update, delete anomalies при плохом дизайне.",
                       "Пример: хранить teacher_name в courses — update anomaly. Правильно teacher_id FK users.",
                       "Практика: нормализовать таблицу заказов с товарами в 3NF.",
                   ]), "Text"),
            lesson("SQL SELECT и JOIN", "WHERE, ORDER BY, INNER/LEFT JOIN.",
                   topic_body("Деректер қоры", "SQL SELECT", [
                       "SELECT columns FROM table WHERE condition ORDER BY col LIMIT n. WHERE operators =, <>, >, IN, LIKE, BETWEEN, IS NULL.",
                       "JOIN: INNER JOIN — только совпадения, LEFT JOIN — все из left + matches right. ON join condition.",
                       "Aggregate: COUNT, SUM, AVG, MAX, MIN. GROUP BY HAVING filter groups. Subqueries correlated и uncorrelated.",
                       "Index speed lookup но slow insert. EXPLAIN query plan analysis.",
                   ]), "Text"),
            lesson("INSERT, UPDATE, DELETE", "DML и целостность данных.",
                   topic_body("Деректер қоры", "DML операции", [
                       "INSERT INTO users (email, role) VALUES ('a@k.kz', 'student'). UPDATE ... SET ... WHERE — always WHERE! DELETE аналогично.",
                       "Transactions BEGIN COMMIT ROLLBACK. ACID: Atomicity, Consistency, Isolation, Durability. Isolation levels READ COMMITTED, SERIALIZABLE.",
                       "Triggers stored procedures business rules DB level. ORM SQLAlchemy db.session.add commit — abstraction.",
                       "Soft delete is_deleted flag vs hard delete GDPR considerations.",
                   ]), "PDF"),
            lesson("Индексы и оптимизация", "B-tree, EXPLAIN, медленные запросы.",
                   topic_body("Деректер қоры", "Индексы", [
                       "CREATE INDEX idx_email ON users(email). B-tree default. Composite index (course_id, student_id). Covering index includes columns.",
                       "When not to index: small tables, high write ratio. N+1 query problem ORM — eager loading joinedload.",
                       "Backup: pg_dump, sqlite .backup. Replication master-slave read scaling.",
                       "Security: SQL injection parameterized queries ORM — never string concat user input.",
                   ]), "Video"),
            lesson("PolyStudy schema case study", "SQLite, SQLAlchemy models analysis.",
                   topic_body("Деректер қоры", "Case study", [
                       "PolyStudy database/database.db SQLite file. Tables users, courses, lessons, quizzes, questions, results, progress, certificates.",
                       "UniqueConstraint student_id lesson_id progress. Certificate uq student course. Relationships cascade delete orphan.",
                       "migrate_db.py schema evolution. seed_data.py demo content. scripts/db_inspect.py inspection tool.",
                       "Student completes lessons progress + quizzes results → certificate issuance business logic in app.py.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("Primary Key не үшін?", "Бірегей идентификатор", "Сортировка", "Шифр", "Backup", "A"),
            q("Foreign Key не істейді?", "Связь кестелер", "Индекс", "View", "Trigger", "A"),
            q("INNER JOIN:", "Барлық сол", "Тек сәйкестік", "Кросс", "Union", "B"),
            q("3NF устраняет:", "Транзитивную зависимость", "PK", "Index", "View", "A"),
            q("ACID A —:", "Atomicity", "Access", "Array", "Auth", "A"),
            q("SQL injection защита:", "Конкатенация", "Parameterized queries", "DELETE ALL", "No WHERE", "B"),
            q("GROUP BY не үшін?", "Агрегация", "Join", "Index", "Grant", "A"),
            q("SQLite PolyStudy:", "NoSQL", "Файл ДБ", "Cloud only", "Graph DB", "B"),
            q("ORM SQLAlchemy:", "Object-Relational Mapping", "Only SQL", "Only JSON", "Cache", "A"),
            q("COMMIT:", "Транзакцияны растау", "Rollback", "Select", "Drop", "A"),
            q("LEFT JOIN:", "Тек inner", "Barлық sol + matches", "Delete", "Union", "B"),
            q("INDEX ускоряет:", "SELECT lookup", "All ops", "Only INSERT", "Backup", "A"),
        ],
    }


def networking_course():
    return {
        "title": "Желілік технологиялар",
        "teacher": "kenzhebekova.m@polytechedu.kz",
        "category": "Желілер",
        "level": "Advanced",
        "description": course_desc(
            "Курс «Желілік технологиялар» OSI/TCP-IP модельдерін, IP адресацияны, маршрутизацияны, DNS, DHCP, "
            "коммутация мен маршрутизацияны, Wi-Fi және қауіпсіз желілік практикаларды қамтиды. Студенттер packet "
            "analysis, subnetting, VLAN негіздерін практикалық зертханаларда меңгереді."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=qiQR5rTSshw",
        "passing_score": 68,
        "modules": [
            lesson("OSI және TCP/IP модельдері", "7 қабат және протоколдар.",
                   topic_body("Желілік технологиялар", "OSI модель", [
                       "OSI 7 layers: Physical, Data Link, Network, Transport, Session, Presentation, Application. TCP/IP 4 layers practical Internet.",
                       "Encapsulation: data → segment → packet → frame. PDU names per layer. Hub vs Switch vs Router functions.",
                       "TCP reliable connection-oriented, UDP fast connectionless. Port numbers identify services: 80 HTTP, 443 HTTPS, 22 SSH.",
                       "Wireshark capture analysis lab exercise.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=qiQR5rTSshw"),
            lesson("IP адресация и subnetting", "IPv4, маска, CIDR.",
                   topic_body("Желілік технологиялар", "Subnetting", [
                       "IPv4 32 bit dotted decimal 192.168.1.1. Subnet mask /24 = 255.255.255.0. Network vs host portion.",
                       "CIDR notation /26. Calculating hosts 2^(32-prefix)-2. Private ranges 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16.",
                       "IPv6 128 bit adoption. NAT translation private to public. Default gateway routing.",
                       "Practice: divide 192.168.10.0/24 into 4 subnets.",
                   ]), "Text"),
            lesson("Маршрутизация", "Static, dynamic, RIP, OSPF basics.",
                   topic_body("Желілік технологиялар", "Маршрутизация", [
                       "Routing table destination, next hop, metric. Static routes admin config. Dynamic RIP OSPF BGP ISP level.",
                       "Traceroute path discovery. AS autonomous systems Internet structure.",
                       "Router functions layer 3. Longest prefix match forwarding decision.",
                   ]), "PDF"),
            lesson("DNS и DHCP", "Name resolution и автоматическая конфигурация.",
                   topic_body("Желілік технологиялар", "DNS DHCP", [
                       "DNS hierarchical: root .com .kz. A record IP, CNAME alias, MX mail. dig nslookup tools.",
                       "DHCP DORA Discover Offer Request Ack. IP lease time, reservation, scope options gateway DNS.",
                       "PolyStudy LAN access http://192.168.x.x:5000 DNS not required IP direct.",
                   ]), "Text"),
            lesson("Коммутация и VLAN", "Switch, STP, 802.1Q.",
                   topic_body("Желілік технологиялар", "VLAN", [
                       "Switch MAC address table learning flooding. VLAN logical segmentation broadcast domain. 802.1Q tag.",
                       "STP spanning tree loop prevention. Trunk vs access ports.",
                       "Wireless 802.11 WPA3 security.",
                   ]), "Video"),
        ],
        "test_questions": [
            q("TCP/IP Transport layer протокол:", "IP", "TCP", "Ethernet", "HTTP", "B"),
            q("Port 443:", "HTTP", "HTTPS", "FTP", "DNS", "B"),
            q("/24 маска:", "255.255.255.0", "255.0.0.0", "/8 only", "IPv6", "A"),
            q("DNS A record:", "IP address", "Mail", "Alias", "Text", "A"),
            q("DHCP не береді:", "IP automatically", "Manual only", "DNS option", "Gateway", "B"),
            q("Switch layer:", "2", "3 only", "7", "1 only", "A"),
            q("Private IP:", "8.8.8.8", "192.168.1.1", "1.1.1.1", "Public only", "B"),
            q("UDP:", "Connectionless", "Reliable", "Ordered", "Encrypted", "A"),
            q("VLAN:", "Logical segmentation", "Physical cable", "DNS", "DHCP", "A"),
            q("Router layer:", "3", "2", "1", "7", "A"),
        ],
    }


def cybersecurity_course():
    return {
        "title": "Киберқауіпсіздік",
        "teacher": "omarov.b@polytechedu.kz",
        "category": "Қауіпсіздік",
        "level": "Intermediate",
        "description": course_desc(
            "Курс киберқауіпсіздік негіздерін: CIA triad, аутентификация, авторизация, криптография, "
            "пентест этикасы, SOC, инциденттерге жауап беру, OWASP Top 10 веб-уязвимостilerini қамтиды."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=inWWhr5tnEA",
        "passing_score": 70,
        "modules": [
            lesson("CIA triad и угрозы", "Confidentiality, Integrity, Availability.",
                   topic_body("Киберқауіпсіздік", "CIA triad", [
                       "Confidentiality — доступ только authorized. Integrity — данные не изменены unauthorized. Availability — сервис доступен legitimate users.",
                       "Threat actors: script kiddies, insiders, nation-state. Vulnerability vs exploit vs risk. Risk = likelihood × impact.",
                       "Defense in depth layers: network, host, application, physical. Security policy organization.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=inWWhr5tnEA"),
            lesson("Аутентификация", "Passwords, MFA, hashing.",
                   topic_body("Киберқауіпсіздік", "Аутентификация", [
                       "Something you know/have/are. Password policies length complexity. MFA TOTP SMS hardware key.",
                       "Hashing bcrypt scrypt argon2 — PolyStudy werkzeug generate_password_hash. Salt per user. Never store plaintext passwords.",
                       "Session management secure cookies HttpOnly SameSite. Brute force rate limiting lockout.",
                   ]), "Text"),
            lesson("Криптография", "Symmetric, asymmetric, TLS.",
                   topic_body("Киберқауіпsіздік", "Криптография", [
                       "AES symmetric fast bulk encryption. RSA ECC asymmetric key exchange digital signatures.",
                       "TLS HTTPS certificate CA chain. Man-in-the-middle prevention cert pinning.",
                       "Hash SHA-256 integrity not encryption.",
                   ]), "PDF"),
            lesson("OWASP Top 10", "Injection, XSS, CSRF.",
                   topic_body("Киберқауіпsіздік", "OWASP", [
                       "SQL injection parameterized queries. XSS escape output Content-Security-Policy. CSRF tokens Flask-WTF.",
                       "Broken access control IDOR check ownership. Security misconfiguration default creds.",
                       "PolyStudy login_required role checks authorization pattern.",
                   ]), "Text"),
            lesson("Инциденты и этика", "IR plan, legal, ethical hacking.",
                   topic_body("Киберқауіпsіздік", "Инциденты", [
                       "Incident response: prepare detect contain eradicate recover lessons. Logging monitoring SIEM.",
                       "Ethical hacking written permission scope. Kazakhstan cyber law awareness.",
                       "Phishing awareness social engineering training.",
                   ]), "Video"),
            lesson("Практика: аудит веб-приложения", "Checklist безопасности.",
                   topic_body("Киберқауіпsіздік", "Аудит", [
                       "Audit PolyStudy: HTTPS production, SECRET_KEY env, file upload validation, session timeout.",
                       "Checklist OWASP ASVS levels. Report findings severity remediation.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("CIA C —:", "Confidentiality", "Control", "Cache", "Code", "A"),
            q("Пароль хранить:", "Plaintext", "Hashed+salt", "Excel", "Email", "B"),
            q("HTTPS:", "TLS", "FTP", "HTTP only", "Telnet", "A"),
            q("SQL injection защита:", "Concat input", "Prepared statements", "DELETE", "No login", "B"),
            q("MFA:", "Multi-factor auth", "Single password", "No auth", "Guest only", "A"),
            q("XSS:", "Cross-site scripting", "Extra SQL", "XML", "XOR", "A"),
            q("CSRF token:", "Forgery protection", "Speed", "CSS", "Cache", "A"),
            q("Risk =", "Likelihood × impact", "Only cost", "Only time", "Users", "A"),
            q("Phishing:", "Social engineering", "Encryption", "Routing", "DNS", "A"),
            q("HttpOnly cookie:", "No JS access", "Public", "Forever", "No secure", "A"),
            q("Integrity:", "Data unchanged", "Speed", "Hide", "Delete", "A"),
            q("Ethical hack needs:", "Permission", "No rules", "Anonymous only", "DDoS", "A"),
        ],
    }


def ai_basics_course():
    return {
        "title": "Жасанды интеллект негіздері",
        "teacher": "seitkali.e@polytechedu.kz",
        "category": "Жасанды интеллект",
        "level": "Beginner",
        "description": course_desc(
            "Курс AI тарихы, search алгоритмдері, knowledge representation, ML кіріспе, neural networks "
            "негіздері, ethics және PolyStudy OpenAI quiz generation мысалын қамтиды."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=ad79nYk2keg",
        "passing_score": 65,
        "modules": [
            lesson("AI тарихы және түрлері", "Weak vs strong AI, Turing test.",
                   topic_body("Жасанды интеллект", "AI тарихы", [
                       "AI 1956 Dartmouth. Symbolic AI expert systems vs statistical ML deep learning era.",
                       "Narrow AI task-specific vs AGI hypothetical. Turing test imitation game limitations.",
                       "Applications: vision NLP robotics recommendation systems.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=ad79nYk2keg"),
            lesson("Search алгоритмдері", "BFS, DFS, A* basics.",
                   topic_body("Жасанды интеллект", "Search", [
                       "State space search graph. BFS shortest unweighted, DFS memory less order. Heuristic A* f=g+h admissible.",
                       "Game trees minimax alpha-beta pruning chess example.",
                   ]), "Text"),
            lesson("Machine Learning кіріспе", "Supervised, unsupervised, metrics.",
                   topic_body("Жасанды интеллект", "ML кіріспе", [
                       "Supervised labeled data classification regression. Unsupervised clustering. Reinforcement reward agent.",
                       "Train validation test split overfitting underfitting. Accuracy precision recall F1 imbalanced data.",
                   ]), "Text"),
            lesson("Neural networks", "Perceptron, backprop overview.",
                   topic_body("Жасанды интеллект", "Neural nets", [
                       "Neuron weighted sum activation ReLU sigmoid. Layers input hidden output. Backpropagation gradient descent.",
                       "Deep learning GPUs large data. CNN images RNN sequences transformers LLM era.",
                   ]), "PDF"),
            lesson("Ethics және AI", "Bias, privacy, regulation.",
                   topic_body("Жасанды интеллект", "Ethics", [
                       "Algorithmic bias training data representation. Privacy GDPR facial recognition concerns.",
                       "Explainability black box models. Kazakhstan AI strategy context.",
                   ]), "Video"),
            lesson("PolyStudy OpenAI интеграция", "Quiz generation pipeline.",
                   topic_body("Жасанды интеллект", "OpenAI case", [
                       "services.py generate_quiz_with_openai course materials prompt JSON questions.",
                       "API key .env security. Teacher review before publish human-in-the-loop.",
                       "Limitations hallucinations verify answers.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("Narrow AI:", "Task-specific", "Human-level all", "No data", "Only rules", "A"),
            q("Supervised ML needs:", "Labels", "No data", "Only GPU", "Manual only", "A"),
            q("Overfitting:", "Memorizes train", "Under trains", "No model", "More data bad", "A"),
            q("BFS uses:", "Queue", "Stack only", "Heap only", "Tree", "A"),
            q("Activation ReLU:", "max(0,x)", "sigmoid only", "random", "zero always", "A"),
            q("LLM era:", "Transformers", "Only rules", "No GPU", "1980 only", "A"),
            q("AI bias from:", "Training data", "Monitor size", "Keyboard", "Cable", "A"),
            q("Turing test:", "Imitation", "Speed", "Memory", "Chess only", "A"),
            q("Unsupervised:", "Clustering", "Labels required", "Only CNN", "Only SQL", "A"),
            q("OpenAI PolyStudy:", "Quiz generation", "Video edit", "Routing", "DNS", "A"),
            q("Validation set:", "Tune hyperparams", "Final test only", "Train only", "Delete", "A"),
            q("Gradient descent:", "Optimize weights", "Sort data", "Encrypt", "Route", "A"),
        ],
    }


def graphic_design_course():
    return {
        "title": "Графикалық дизайн",
        "teacher": "toleubayeva.a@polytechedu.kz",
        "category": "Дизайн",
        "level": "Beginner",
        "description": course_desc(
            "Курс визуалды коммуникация: композиция, түс теориясы, типографика, брендинг, Adobe/Figma негіздері, "
            "UI элементтер дизайны. Студенттер poster, logo, social media kit жобаларын орындайды."
        ),
        "passing_score": 60,
        "modules": [
            lesson("Композиция және визуалды иерархия", "Rule of thirds, balance, contrast.",
                   topic_body("Графикалық дизайн", "Композиция", [
                       "Visual hierarchy guides eye: size color contrast placement. Rule of thirds grid intersection focal points.",
                       "Balance symmetric asymmetric. White space breathing room not empty mistake.",
                       "Gestalt proximity similarity closure continuity.",
                   ]), "Text"),
            lesson("Түс теориясы", "RGB, CMYK, палитра, контраст.",
                   topic_body("Графикалық дизайн", "Түс", [
                       "Color wheel primary secondary complementary. RGB screen CMYK print.",
                       "WCAG contrast ratio accessibility text 4.5:1. Brand palette primary secondary accent neutral.",
                       "PolyStudy dark theme cyan purple emotional tech modern.",
                   ]), "PDF"),
            lesson("Типографика", "Шрифт, кerning, hierarchy.",
                   topic_body("Графикалық дизайн", "Типографика", [
                       "Serif traditional sans modern display decorative. Font pairing max 2-3 families.",
                       "Line height letter spacing readability. Hierarchy H1 body caption sizes weights.",
                       "Inter font PolyStudy Google Fonts web.",
                   ]), "Text"),
            lesson("Figma негіздері", "Frames, components, auto-layout.",
                   topic_body("Графикалық дизайн", "Figma", [
                       "Frames artboards components reusable instances. Auto-layout responsive buttons cards.",
                       "Design tokens colors spacing export CSS dev handoff.",
                   ]), "Video"),
            lesson("Брендинг жобасы", "Logo, guideline, mockups.",
                   topic_body("Графикалық дизайн", "Брендинг", [
                       "Logo types wordmark symbol combination. Brand book colors typography usage rules.",
                       "Mockup presentation client diploma defense.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("Rule of thirds:", "Composition grid", "Color mode", "Font", "Export", "A"),
            q("RGB for:", "Screen", "Print only", "Audio", "3D print", "A"),
            q("White space:", "Visual breathing", "Error", "Fill all", "Hide text", "A"),
            q("WCAG contrast:", "Accessibility", "Speed", "File size", "DNS", "A"),
            q("Sans-serif:", "Modern clean", "Only print", "Illegal", "Video", "A"),
            q("Figma component:", "Reusable element", "Only photo", "Code compile", "Database", "A"),
            q("CMYK:", "Print", "Screen only", "Web only", "Audio", "A"),
            q("Visual hierarchy:", "Guide attention", "Random", "Hide all", "One font only", "A"),
            q("Brand palette:", "Consistent identity", "Random colors", "No logo", "No text", "A"),
            q("Kerning:", "Letter spacing", "Line height", "Page margin", "Video fps", "A"),
        ],
    }


def photography_course():
    return {
        "title": "Фотография негіздері",
        "teacher": "ualiyev.n@polytechedu.kz",
        "category": "Медиа",
        "level": "Beginner",
        "description": course_desc(
            "Курс экспозиция triangle ISO aperture shutter, композиция, жарық, portrait landscape, "
            "RAW vs JPEG, Lightroom basics, этика фотографии."
        ),
        "passing_score": 62,
        "modules": [
            lesson("Экспозиция üçбұрыш", "ISO, диафрагма, выдержка.",
                   topic_body("Фотография", "Экспозиция", [
                       "Exposure triangle ISO sensitivity aperture f-stop shutter speed duration. Stop of light doubling halving.",
                       "Metering modes evaluative center spot. Exposure compensation +/- EV.",
                   ]), "Text"),
            lesson("Композиция фото", "Leading lines, framing, golden ratio.",
                   topic_body("Фотография", "Композиция", [
                       "Leading lines guide viewer. Frame within frame doorway windows. Symmetry patterns negative space.",
                       "Portrait vs landscape orientation storytelling.",
                   ]), "PDF"),
            lesson("Жарық түрлері", "Natural, studio, golden hour.",
                   topic_body("Фотография", "Жарық", [
                       "Hard vs soft light source size distance. Golden hour warm soft shadows. Rembrandt loop butterfly lighting portrait.",
                       "Flash bounce fill ratio.",
                   ]), "Text"),
            lesson("RAW және постобработка", "Lightroom workflow.",
                   topic_body("Фотография", "Post", [
                       "RAW more data recovery highlights shadows. Non-destructive editing Lightroom presets export web sRGB.",
                   ]), "Video"),
            lesson("Жоба: photo series", "Themed 10 photos portfolio.",
                   topic_body("Фотография", "Жоба", [
                       "Series unified theme style editing. Caption metadata copyright. Exhibition diploma presentation.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("ISO controls:", "Sensitivity", "Aperture", "Shutter only", "Lens zoom", "A"),
            q("Wide aperture f/1.8:", "Shallow DOF", "Deep DOF", "Dark only", "No bokeh", "A"),
            q("Golden hour:", "Warm soft light", "Midnight", "Studio only", "Flash only", "A"),
            q("RAW:", "More editing data", "Smaller always", "No color", "Video", "A"),
            q("Shutter speed fast:", "Freeze motion", "Blur motion", "Change ISO", "Zoom", "A"),
            q("Leading lines:", "Composition", "ISO", "White balance", "Export", "A"),
            q("Soft light:", "Large source", "Tiny source", "No shadow", "Black only", "A"),
            q("sRGB export:", "Web display", "Print CMYK", "RAW", "Audio", "A"),
            q("Exposure compensation:", "Adjust brightness", "Focus", "Zoom", "Crop only", "A"),
            q("Portrait orientation:", "Vertical frame", "Horizontal only", "Square only", "Panorama", "A"),
        ],
    }


def video_editing_course():
    return {
        "title": "Видеомонтаж",
        "teacher": "kasymova.g@polytechedu.kz",
        "category": "Медиа",
        "level": "Intermediate",
        "description": course_desc(
            "Курс видео production pipeline: pre-production, shooting, editing Premiere/DaVinci, "
            "cuts transitions color audio export platforms."
        ),
        "passing_score": 68,
        "modules": [
            lesson("Pre-production", "Script, storyboard, shot list.",
                   topic_body("Видеомонтаж", "Pre-production", [
                       "Script scene breakdown. Storyboard visual plan. Shot list coverage angles B-roll.",
                       "Budget schedule locations permissions.",
                   ]), "Text"),
            lesson("Montage theory", "Continuity, jump cut, pacing.",
                   topic_body("Видеомонтаж", "Montage", [
                       "Continuity editing 180 rule eyeline match. Jump cut time skip intentional. Pace rhythm music sync.",
                       "J-cut L-cut audio leads video.",
                   ]), "PDF"),
            lesson("Premiere/DaVinci basics", "Timeline, cuts, titles.",
                   topic_body("Видеомонтаж", "Software", [
                       "Timeline tracks video audio. Razor cut trim ripple. Text titles lower thirds.",
                       "Proxy editing 4K performance.",
                   ]), "Video"),
            lesson("Color и audio", "Grading, noise reduction, mix.",
                   topic_body("Видеомонтаж", "Color audio", [
                       "Color correction exposure white balance then grade look LUT. Audio levels -14 LUFS streaming dialogue music balance.",
                   ]), "Text"),
            lesson("Export и delivery", "Codecs, YouTube settings.",
                   topic_body("Видеомонтаж", "Export", [
                       "H.264 MP4 YouTube 1080p bitrate. Thumbnail title SEO. PolyStudy lesson youtube_url embed.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=HlsjY-miFtI"),
        ],
        "test_questions": [
            q("180 degree rule:", "Spatial continuity", "Color grade", "Export", "Script", "A"),
            q("B-roll:", "Supplemental footage", "Main audio", "Title only", "Credits only", "A"),
            q("J-cut:", "Audio before video", "Video before audio", "No cut", "Jump only", "A"),
            q("Proxy editing:", "Performance", "Final export", "Color only", "Audio only", "A"),
            q("H.264:", "Common codec", "Raw photo", "Vector", "Font", "A"),
            q("Storyboard:", "Visual plan", "Final mix", "Legal", "Hosting", "A"),
            q("LUT:", "Color look", "Lens", "Mic", "Tripod", "A"),
            q("Eyeline match:", "Continuity", "Jump cut", "Fade", "Glitch", "A"),
            q("Dialogue mix priority:", "Clear speech", "Music loudest", "Mute all", "Random", "A"),
            q("Shot list:", "Planned shots", "Random shoot", "Only audio", "Only text", "A"),
        ],
    }


def java_course():
    return {
        "title": "Java Programming",
        "teacher": "rakhimov.t@polytechedu.kz",
        "category": "Programming",
        "level": "Intermediate",
        "description": course_desc(
            "Course covers Java syntax, OOP pillars, collections, exceptions, streams, Maven, "
            "JUnit testing and console/small GUI projects for college IT programs."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=eIrMbAQSU34",
        "passing_score": 74,
        "modules": [
            lesson("Java platform and syntax", "JVM, JDK, main method, types.",
                   topic_body("Java Programming", "Platform", [
                       "Write once run anywhere JVM bytecode. JDK compile javac run java. main method entry static void.",
                       "Primitives int double boolean vs reference types String objects. Strong typing.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=eIrMbAQSU34"),
            lesson("OOP in Java", "Classes, inheritance, polymorphism.",
                   topic_body("Java Programming", "OOP", [
                       "Encapsulation private fields getters setters. Inheritance extends super. Polymorphism override interface implements.",
                       "Abstract classes vs interfaces Java 8+ default methods.",
                   ]), "Text"),
            lesson("Collections Framework", "List, Set, Map, generics.",
                   topic_body("Java Programming", "Collections", [
                       "ArrayList LinkedList HashMap HashSet. Generics List<String> type safety. Iterator enhanced for loop.",
                       "Comparable Comparator sorting.",
                   ]), "Text"),
            lesson("Exceptions and IO", "try-catch, files, NIO.",
                   topic_body("Java Programming", "Exceptions", [
                       "Checked vs unchecked exceptions. try-with-resources AutoCloseable. Files readAllLines Path.",
                   ]), "PDF"),
            lesson("Streams and lambdas", "Functional style Java 8+.",
                   topic_body("Java Programming", "Streams", [
                       "Lambda (x)->x*2. Stream filter map collect. Optional null safety.",
                   ]), "Video"),
            lesson("Maven and JUnit", "Build tool and unit tests.",
                   topic_body("Java Programming", "Maven JUnit", [
                       "pom.xml dependencies. mvn test. @Test assertEquals JUnit 5.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("JVM role:", "Run bytecode", "Write HTML", "Design UI", "Compile only", "A"),
            q("Java main signature:", "public static void main", "void main", "static main", "public main", "A"),
            q("Encapsulation hides:", "Implementation details", "Main method", "JVM", "Bytecode", "A"),
            q("extends keyword:", "Inheritance", "Interface", "Package", "Import", "A"),
            q("HashMap stores:", "Key-value pairs", "Only indices", "Sorted only", "Primitives only", "A"),
            q("Checked exception:", "Must handle", "Never occurs", "Runtime only", "Ignored", "A"),
            q("Generics purpose:", "Type safety", "Speed only", "GUI", "Network", "A"),
            q("Lambda introduced:", "Java 8", "Java 1.0", "Python", "HTML", "A"),
            q("JUnit used for:", "Unit testing", "Deployment", "CSS", "SQL only", "A"),
            q("interface implements:", "Contract", "Multiple inheritance class", "Bytecode", "JVM config", "A"),
            q("ArrayList:", "Dynamic list", "Fixed array only", "Map", "Set only", "A"),
            q("try-with-resources:", "Auto-close", "No catch", "No finally", "Compile skip", "A"),
        ],
    }


def ml_course():
    return {
        "title": "Machine Learning",
        "teacher": "nurtazina.a@polytechedu.kz",
        "category": "Data Science",
        "level": "Advanced",
        "description": course_desc(
            "Advanced ML: linear/logistic regression, decision trees, random forest, SVM intro, "
            "feature engineering, cross-validation, scikit-learn pipelines, model deployment overview."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=ukzFI-9rQD8",
        "passing_score": 78,
        "modules": [
            lesson("ML workflow", "Problem framing, CRISP-DM.",
                   topic_body("Machine Learning", "Workflow", [
                       "Define business problem metric success. Data collection cleaning EDA visualization.",
                       "CRISP-DM iterative phases deployment monitoring drift.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=ukzFI-9rQD8"),
            lesson("Linear and logistic regression", "Loss, gradient descent.",
                   topic_body("Machine Learning", "Regression", [
                       "Linear predict continuous y=wx+b MSE loss. Logistic sigmoid classification cross-entropy.",
                       "Regularization L1 L2 overfitting control.",
                   ]), "Text"),
            lesson("Decision trees and ensembles", "RF, GBM intro.",
                   topic_body("Machine Learning", "Trees", [
                       "Split criteria Gini entropy. Random Forest bagging. Gradient boosting sequential error correction.",
                   ]), "Text"),
            lesson("Feature engineering", "Scaling, encoding, selection.",
                   topic_body("Machine Learning", "Features", [
                       "StandardScaler one-hot encoding missing imputation. PCA dimensionality reduction.",
                   ]), "PDF"),
            lesson("Model evaluation", "CV, ROC, hyperparameter tuning.",
                   topic_body("Machine Learning", "Evaluation", [
                       "k-fold cross-validation GridSearchCV. ROC AUC threshold tuning imbalanced classes.",
                   ]), "Video"),
            lesson("Deployment intro", "Pickle, API, ethics.",
                   topic_body("Machine Learning", "Deployment", [
                       "Save model joblib pickle. REST API Flask predict endpoint monitor performance fairness.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("Supervised learning uses:", "Labeled data", "No labels", "No data", "Only rules", "A"),
            q("MSE for:", "Regression", "Clustering only", "Routing", "HTML", "A"),
            q("Logistic regression predicts:", "Probability class", "Always linear", "Time series only", "Images only", "A"),
            q("Random Forest:", "Ensemble trees", "Single neuron", "SQL query", "Sort", "A"),
            q("Overfitting means:", "High train low test", "Low both", "Perfect generalize", "No model", "A"),
            q("k-fold CV:", "Robust evaluation", "No validation", "Only train", "Delete test", "A"),
            q("One-hot encoding:", "Categorical features", "Images", "Audio", "Network", "A"),
            q("ROC AUC:", "Classifier performance", "Regression loss", "Cluster count", "Memory", "A"),
            q("L2 regularization:", "Penalize large weights", "Remove data", "Add labels", "Encrypt", "A"),
            q("Gradient boosting:", "Sequential trees", "One tree only", "No training", "Unsupervised only", "A"),
            q("StandardScaler:", "Feature scaling", "Label encode", "Train test swap", "Deploy", "A"),
            q("Class imbalance fix:", "SMOTE weights", "Ignore minority", "Delete majority", "No metric", "A"),
        ],
    }


def sql_course():
    return {
        "title": "SQL Fundamentals",
        "teacher": "dosov.e@polytechedu.kz",
        "category": "Databases",
        "level": "Beginner",
        "description": course_desc(
            "Beginner SQL course: SELECT, filtering, joins, aggregates, subqueries, INSERT UPDATE DELETE, "
            "CREATE TABLE, keys, indexes, SQLite practice aligned with PolyStudy schema."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=HXV3zeQKqGY",
        "passing_score": 70,
        "modules": [
            lesson("Introduction to SQL", "Relational basics and SQLite.",
                   topic_body("SQL Fundamentals", "Introduction", [
                       "SQL Structured Query Language relational databases. SQLite file-based PolyStudy database.db.",
                       "Tables rows columns schema DDL DML DCL.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=HXV3zeQKqGY"),
            lesson("SELECT and filtering", "WHERE, ORDER BY, LIMIT.",
                   topic_body("SQL Fundamentals", "SELECT", [
                       "SELECT * FROM users WHERE role='student' ORDER BY created_at DESC LIMIT 10.",
                       "Operators AND OR NOT IN LIKE NULL handling.",
                   ]), "Text"),
            lesson("JOIN operations", "INNER LEFT multiple tables.",
                   topic_body("SQL Fundamentals", "JOIN", [
                       "JOIN courses ON courses.teacher_id=users.id. Alias u c readable queries.",
                   ]), "Text"),
            lesson("Aggregates and GROUP BY", "COUNT SUM AVG HAVING.",
                   topic_body("SQL Fundamentals", "Aggregates", [
                       "SELECT course_id, COUNT(*) FROM progress GROUP BY course_id HAVING COUNT(*)>5.",
                   ]), "PDF"),
            lesson("Modifying data", "INSERT UPDATE DELETE transactions.",
                   topic_body("SQL Fundamentals", "DML", [
                       "INSERT UPDATE DELETE always WHERE clause test SELECT first. BEGIN TRANSACTION COMMIT.",
                   ]), "Video"),
            lesson("Schema design practice", "CREATE TABLE constraints.",
                   topic_body("SQL Fundamentals", "Schema", [
                       "CREATE TABLE quizzes(id INTEGER PRIMARY KEY, title TEXT, passing_score INT). FOREIGN KEY REFERENCES.",
                       "Mirror PolyStudy models Quiz Question Progress.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("SQL stands for:", "Structured Query Language", "Simple Question List", "System Queue", "Schema Quick", "A"),
            q("SELECT retrieves:", "Data", "Hardware", "Network", "CSS", "A"),
            q("WHERE filters:", "Rows", "Columns only", "Tables delete", "Users only", "A"),
            q("INNER JOIN returns:", "Matching rows", "All left only", "Duplicates only", "Empty", "A"),
            q("COUNT(*) counts:", "Rows", "Columns", "Tables", "Indexes", "A"),
            q("GROUP BY used with:", "Aggregates", "DROP", "CREATE", "GRANT", "A"),
            q("PRIMARY KEY:", "Unique identifier", "Optional duplicate", "Index only", "View", "A"),
            q("DELETE without WHERE:", "Deletes all rows", "Safe", "Updates", "Creates", "A"),
            q("HAVING filters:", "Groups", "Rows before group", "Columns", "Joins", "A"),
            q("FOREIGN KEY:", "Referential integrity", "Speed only", "Color", "Font", "A"),
            q("ORDER BY:", "Sort results", "Filter", "Join", "Insert", "A"),
            q("SQLite file PolyStudy:", "database.db", "style.css", "app.py", "index.html", "A"),
        ],
    }


def uiux_course():
    return {
        "title": "UI/UX Design",
        "teacher": "zhumabek.a@polytechedu.kz",
        "category": "Design",
        "level": "Intermediate",
        "description": course_desc(
            "UI/UX course: user research, personas, journey maps, wireframes, prototypes, usability testing, "
            "design systems, accessibility WCAG, PolyStudy student flow case study."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=c9WgN0ZHTuk",
        "passing_score": 72,
        "modules": [
            lesson("UX vs UI", "User needs and visual interface.",
                   topic_body("UI/UX Design", "UX vs UI", [
                       "UX overall experience research flows usability. UI visual components typography color.",
                       "Double diamond discover define develop deliver.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=c9WgN0ZHTuk"),
            lesson("User research", "Interviews, surveys, personas.",
                   topic_body("UI/UX Design", "Research", [
                       "Qualitative interviews contextual inquiry. Quantitative surveys analytics. Persona fictional representative user.",
                   ]), "Text"),
            lesson("Information architecture", "Sitemap, navigation, flows.",
                   topic_body("UI/UX Design", "IA", [
                       "Card sorting categories. User flow login dashboard course quiz certificate.",
                       "PolyStudy role-based navigation admin teacher student.",
                   ]), "Text"),
            lesson("Wireframes and prototypes", "Low to high fidelity Figma.",
                   topic_body("UI/UX Design", "Prototypes", [
                       "Low fi paper sketch high fi interactive prototype clickable test before code.",
                   ]), "PDF"),
            lesson("Usability testing", "Tasks, metrics, iteration.",
                   topic_body("UI/UX Design", "Testing", [
                       "Think aloud protocol task success time errors SUS questionnaire iterate design.",
                   ]), "Video"),
            lesson("Design system", "Components, tokens, dark theme.",
                   topic_body("UI/UX Design", "Design system", [
                       "Buttons inputs cards glass morphism PolyStudy style.css tokens consistency scale.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("UX focuses on:", "Overall experience", "Only colors", "Only code", "Server", "A"),
            q("Persona is:", "Representative user profile", "Logo", "Database", "API", "A"),
            q("Wireframe:", "Layout structure", "Final code", "Production photo", "Legal doc", "A"),
            q("Usability test measures:", "Task success", "Server CPU", "SQL speed", "DNS", "A"),
            q("IA means:", "Information architecture", "Internet access", "Image API", "Input array", "A"),
            q("High-fidelity prototype:", "Interactive detailed", "Paper only", "No click", "Backend only", "A"),
            q("WCAG relates to:", "Accessibility", "Cloud", "Java", "Network", "A"),
            q("Card sorting helps:", "Organize content", "Edit video", "Compile Java", "Route packets", "A"),
            q("Design tokens:", "Consistent variables", "Random styles", "SQL keys", "Logs", "A"),
            q("User journey map:", "Experience over time", "Network map", "DB schema", "Git tree", "A"),
            q("Think aloud:", "User verbalizes thoughts", "Silent only", "No tasks", "Code review", "A"),
            q("PolyStudy roles UX:", "Different nav per role", "One page all", "No login", "No student", "A"),
        ],
    }


def mobile_course():
    return {
        "title": "Mobile Development",
        "teacher": "ibragimov.a@polytechedu.kz",
        "category": "Mobile",
        "level": "Advanced",
        "description": course_desc(
            "Mobile dev Android Kotlin/Java intro, iOS Swift overview, React Native cross-platform, "
            "UI components, navigation, API integration, publishing basics."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=VozPNrt-LfE",
        "passing_score": 76,
        "modules": [
            lesson("Mobile ecosystem", "Native vs cross-platform.",
                   topic_body("Mobile Development", "Ecosystem", [
                       "Android Kotlin Java Jetpack Compose. iOS Swift SwiftUI. React Native Flutter cross-platform tradeoffs.",
                       "App Store Google Play guidelines review process.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=VozPNrt-LfE"),
            lesson("Android basics", "Activities, layouts XML/Compose.",
                   topic_body("Mobile Development", "Android", [
                       "Activity lifecycle onCreate onResume. Layout Linear Constraint Compose Column Row.",
                   ]), "Text"),
            lesson("Navigation and state", "Screens, ViewModel, REST.",
                   topic_body("Mobile Development", "Navigation", [
                       "Navigation component routes. ViewModel survive rotation. Retrofit API calls JSON parsing.",
                   ]), "Text"),
            lesson("iOS overview", "SwiftUI structure.",
                   topic_body("Mobile Development", "iOS", [
                       "SwiftUI View struct body State ObservableObject. Xcode simulator.",
                   ]), "PDF"),
            lesson("Cross-platform RN", "Components, FlatList, fetch.",
                   topic_body("Mobile Development", "React Native", [
                       "Component JSX StyleSheet FlatList TouchableOpacity fetch API same as web skills.",
                   ]), "Video"),
            lesson("Publish and security", "Signing, permissions, OWASP mobile.",
                   topic_body("Mobile Development", "Publish", [
                       "Keystore signing permissions runtime storage camera. OWASP mobile top 10 insecure storage.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("Kotlin primary for:", "Android", "iOS only", "Windows kernel", "Router", "A"),
            q("Swift used for:", "iOS", "Android only", "Linux only", "SQL", "A"),
            q("Cross-platform benefit:", "Shared codebase", "No UI", "No API", "No store", "A"),
            q("Activity lifecycle:", "onCreate onResume", "Only main", "SQL query", "DNS", "A"),
            q("ViewModel helps:", "Survive rotation", "Replace DB", "Compile CSS", "Route IP", "A"),
            q("React Native language:", "JavaScript", "Swift only", "Kotlin only", "SQL", "A"),
            q("App signing:", "Identity verification", "Optional skip", "Only debug", "No Google", "A"),
            q("Retrofit:", "HTTP client Android", "Database", "Camera", "GPS only", "A"),
            q("FlatList:", "Scrollable list RN", "Static text", "SQL table", "Route table", "A"),
            q("Runtime permissions:", "User grant", "Always allow", "No need", "Admin only", "A"),
            q("Jetpack Compose:", "Modern Android UI", "iOS only", "Database", "Network", "A"),
            q("OWASP mobile:", "Security risks", "Color palette", "Font size", "Marketing", "A"),
        ],
    }


def cloud_course():
    return {
        "title": "Cloud Computing",
        "teacher": "sabitova.a@polytechedu.kz",
        "category": "Cloud",
        "level": "Advanced",
        "description": course_desc(
            "Cloud fundamentals IaaS PaaS SaaS, AWS/Azure/GCP overview, VMs, storage, networking VPC, "
            "containers Docker Kubernetes intro, DevOps CI/CD, IaC Terraform basics, cost optimization."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=18ECWRtl2KA",
        "passing_score": 80,
        "modules": [
            lesson("Cloud models", "IaaS PaaS SaaS deployment models.",
                   topic_body("Cloud Computing", "Cloud models", [
                       "IaaS virtual machines AWS EC2. PaaS managed runtime Heroku Elastic Beanstalk. SaaS Gmail Office365.",
                       "Public private hybrid multi-cloud strategies.",
                   ]), "YouTube", "https://www.youtube.com/watch?v=18ECWRtl2KA"),
            lesson("Compute and storage", "VM, object storage, databases.",
                   topic_body("Cloud Computing", "Compute storage", [
                       "EC2 instances types sizing. S3 object storage buckets lifecycle. RDS managed SQL.",
                       "PolyStudy on-prem Flask vs cloud PaaS deployment comparison.",
                   ]), "Text"),
            lesson("Networking VPC", "Subnets, security groups, load balancer.",
                   topic_body("Cloud Computing", "VPC", [
                       "VPC isolated network subnets public private NAT gateway. Security group firewall rules ALB traffic distribution.",
                   ]), "Text"),
            lesson("Containers Docker", "Images, Dockerfile, compose.",
                   topic_body("Cloud Computing", "Docker", [
                       "Container vs VM isolation layers. Dockerfile FROM RUN COPY CMD. docker-compose multi-service.",
                       "Containerize Flask app gunicorn production not dev server.",
                   ]), "PDF"),
            lesson("Kubernetes intro", "Pods, services, deployments.",
                   topic_body("Cloud Computing", "Kubernetes", [
                       "Orchestration scale self-heal. Pod smallest unit Deployment replicaSet Service ClusterIP LoadBalancer.",
                   ]), "Video"),
            lesson("DevOps CI/CD", "GitHub Actions, monitoring.",
                   topic_body("Cloud Computing", "DevOps", [
                       "CI pipeline test lint build CD deploy. Infrastructure as Code Terraform state. CloudWatch logs metrics alerts cost billing budgets.",
                   ]), "Text"),
        ],
        "test_questions": [
            q("IaaS provides:", "Virtual infrastructure", "Only email", "Only IDE", "Only DNS", "A"),
            q("S3 is:", "Object storage", "Relational DB", "VM", "Load balancer", "A"),
            q("Docker container:", "App isolation", "Physical server", "Only DNS", "Only CSS", "A"),
            q("Kubernetes orchestrates:", "Containers", "Photos", "Fonts", "PDF only", "A"),
            q("VPC is:", "Virtual private cloud", "Video codec", "Version control", "Visual design", "A"),
            q("SaaS example:", "Gmail", "Raw EC2", "Custom kernel", "Cable", "A"),
            q("CI/CD automates:", "Build test deploy", "Only design", "Only photos", "Only SQL manual", "A"),
            q("Security group:", "Virtual firewall", "User group", "Git branch", "CSS class", "A"),
            q("Terraform:", "Infrastructure as Code", "ML framework", "Photo editor", "Browser", "A"),
            q("Load balancer:", "Distributes traffic", "Stores objects", "Compiles Java", "Edits video", "A"),
            q("Production Flask use:", "gunicorn/uWSGI", "dev server only", "No server", "FTP", "A"),
            q("Hybrid cloud:", "Public + private mix", "No internet", "Only mobile", "Only desktop", "A"),
        ],
    }


ALL_COURSES = [
    web_dev_course(),
    database_course(),
    networking_course(),
    cybersecurity_course(),
    ai_basics_course(),
    graphic_design_course(),
    photography_course(),
    video_editing_course(),
    java_course(),
    ml_course(),
    sql_course(),
    uiux_course(),
    mobile_course(),
    cloud_course(),
]
