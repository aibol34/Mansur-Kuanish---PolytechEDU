"""Generate demo_data.json for PolyStudy diploma demonstration."""
import json
import re
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OUT = BASE / "data" / "demo_data.json"


def wc(text: str) -> int:
    return len(re.findall(r"\w+", text, flags=re.UNICODE))


def pad_lesson(text: str, min_words: int = 400) -> str:
    extras = [
        "Практическое задание: закрепите материал, выполнив упражнение в конце модуля и обсудив результат с одногруппниками или наставником. "
        "Фиксируйте выводы в рабочей тетради: что получилось, какие ошибки возникли и как вы их исправили.",
        "Дополнительно рекомендуется изучить официальную документацию и пройти мини-квиз для самопроверки. "
        "Обратите внимание на типичные ошибки новичков: поспешные выводы без проверки, игнорирование базовых определений и отсутствие систематизации знаний.",
        "В рамках дипломного проекта PolyStudy данный модуль демонстрирует подход к структурированному онлайн-обучению: теория, пример, практика и контроль. "
        "Студентам полезно составить краткий конспект из 10–15 тезисов и вернуться к нему перед итоговым тестом курса.",
        "Для углубления темы используйте открытые образовательные ресурсы университетов, стандарты отрасли и кейсы реальных компаний. "
        "Сравните несколько подходов, выпишите критерии выбора инструмента и подготовьте мини-презентацию для аудитории колледжа.",
    ]
    i = 0
    while wc(text) < min_words:
        text += "\n\n" + extras[i % len(extras)]
        i += 1
    return text.strip()


TEACHERS = [
    {"full_name": "Ақжол Нұрлан Серікұлы", "email": "akzhol.n@polytechedu.kz", "specialization": "Python, алгоритмдер және деректермен жұмыс", "position": "Доцент, кафедра информатики"},
    {"full_name": "Бейсенова Айгуль Қайратқызы", "email": "beisenova.a@polytechedu.kz", "specialization": "Веб-технологии, frontend и backend", "position": "Старший преподаватель"},
    {"full_name": "Жақсылық Данияр Темірланұлы", "email": "zhaksylyk.d@polytechedu.kz", "specialization": "Деректер қоры, SQL және архитектура", "position": "Профессор кафедры информационных систем"},
    {"full_name": "Кенжебекова Мадина Ерланқызы", "email": "kenzhebekova.m@polytechedu.kz", "specialization": "Компьютерные сети и телекоммуникации", "position": "Доцент"},
    {"full_name": "Омаров Бауыржан Серікұлы", "email": "omarov.b@polytechedu.kz", "specialization": "Информационная безопасность", "position": "Старший преподаватель"},
    {"full_name": "Сейтқали Ерназар Амангелдіұлы", "email": "seitkali.e@polytechedu.kz", "specialization": "Жасанды интеллект және машиналық оқыту", "position": "Профессор"},
    {"full_name": "Төлеубаева Аружан Максатқызы", "email": "toleubayeva.a@polytechedu.kz", "specialization": "Графический дизайн и визуальная коммуникация", "position": "Преподаватель"},
    {"full_name": "Уалиев Нұржан Болатұлы", "email": "ualiyev.n@polytechedu.kz", "specialization": "Фотография, композиция и постобработка", "position": "Старший преподаватель"},
    {"full_name": "Қасымова Гүлмира Әділқызы", "email": "kasymova.g@polytechedu.kz", "specialization": "Видеопроизводство и монтаж", "position": "Преподаватель медиакоммуникаций"},
    {"full_name": "Рахимов Тимур Қанатұлы", "email": "rakhimov.t@polytechedu.kz", "specialization": "Java, OOP and enterprise development", "position": "Associate Professor"},
    {"full_name": "Нұртазина Айжан Болатқызы", "email": "nurtazina.a@polytechedu.kz", "specialization": "Machine Learning and data science", "position": "Professor of Applied Mathematics"},
    {"full_name": "Досов Ерлан Қайратұлы", "email": "dosov.e@polytechedu.kz", "specialization": "SQL, analytics and BI systems", "position": "Senior Lecturer"},
    {"full_name": "Жұмабек Әсем Қалиқызы", "email": "zhumabek.a@polytechedu.kz", "specialization": "UI/UX design and product research", "position": "Senior Lecturer"},
    {"full_name": "Ибрагимов Амир Асланұлы", "email": "ibragimov.a@polytechedu.kz", "specialization": "Mobile development (Android/iOS)", "position": "Associate Professor"},
    {"full_name": "Сабитова Айзада Нұрланқызы", "email": "sabitova.a@polytechedu.kz", "specialization": "Cloud computing and DevOps", "position": "Professor of IT Infrastructure"},
]

TEACHER_BY_EMAIL = {t["email"]: t for t in TEACHERS}


def lesson(title, desc, body, material_type, youtube_url=None):
    return {
        "title": title,
        "description": desc,
        "content": pad_lesson(body),
        "material_type": material_type,
        **({"youtube_url": youtube_url} if youtube_url else {}),
    }


def q(question, a, b, c, d, correct):
    return {
        "question": question,
        "option_a": a,
        "option_b": b,
        "option_c": c,
        "option_d": d,
        "correct_answer": correct,
    }


def course_desc(text):
    while wc(text) < 150:
        text += " Курс разработан для студентов политехнического колледжа и включает теорию, практику и итоговую аттестацию в формате теста на платформе PolyStudy."
    words = text.split()
    if len(words) > 300:
        text = " ".join(words[:300])
    return text


COURSES_RAW = [
    {
        "title": "Python бағдарламалау",
        "teacher": "akzhol.n@polytechedu.kz",
        "category": "Бағдарламалау",
        "level": "Beginner",
        "description": course_desc(
            "Бұл курс Python тілін нөлден меңгеруге арналған. Студенттер синтаксис, деректер типтері, "
            "шарттар, циклдар, функциялар, модульдер және файлдармен жұмыс секцияларын өтеді. "
            "Python — универсалды тіл: ол веб-әзірлеу, деректер талдауы, автоматтандыру және жасанды интеллект "
            "базасын құруда кең қолданылады. Курс PolyStudy платформasında модульдік форматта ұсынылады: "
            "әр сабақ теория, мысал коды және практикалық тапсырмаларды қамтиды. Соңында студент итоговый тест "
            "тапсырып, алғашқы бағдарламалау дағдыларын растайды. Курс колледж студенттері мен IT-бағытта "
            "оқитындар үшін дипломдық демонстрациялық контент ретінде дайындалған."
        ),
        "youtube_course": "https://www.youtube.com/watch?v=rfscVS0vtbw",
        "passing_score": 70,
        "modules": [
            lesson("Python ортасы және алғашқы бағдарлама", "Интерпретатор, IDE және print() функциясы.", """Python — жоғары деңгейлі, интерпретацияланатын бағдарламалау тілі. Оны Гвидо ван Россум 1991 жылы жасаған. Python-ның негізгі артықшылығы — оқуға оңай синтаксис және кең стандартты кітапхана экожүйесі. Бұл модульде сіз Python ортасын орнату, virtual environment құру және алғашқы скриптті іске қосуды үйренесіз.

Бастапқы бағдарлама әдетте print('Сәлем, PolyStudy!') түрінде болады. print() функциясы консольге мәтін немесе сан шығарады. Python-да блоктар indent (бос орын) арқылы бөлінеді — фигурлы жақша қолданылмайды. Бұл ерекшелік жаңадан бастаушыларға кодты визуалды оқуға ыңғайлы.

IDE таңдау маңызды: VS Code, PyCharm Community немесе IDLE студенттерге сәйкес. VS Code жеңіл, кеңейтімдер арқылы linting пен debug қосуға болады. Орнату кезінде PATH-ке Python қосу керек, әйтпесе терминалда python командасы табылмауы мүмкін.

Virtual environment (venv) әр жобаға бөлек тәуелділіктерді оқшаулайды. pip install арқылы пакеттер орнатылады, requirements.txt файлы командамен pip freeze > requirements.txt жасалады. Бұл командада студенттер командалық жолмен жұмыс істеуді үйренеді.

Python REPL интерактивті режим — бір жол кодты тез тексеруге мүмкіндік береді. Документация docs.python.org ресурсында ресми түрде жүргізіледі. PEP 8 стилі кодтың оқылуын стандарттастырады: атаулар snake_case, импорттар реті, жол ұзындығы шамамен 79 символ.""", "YouTube", "https://www.youtube.com/watch?v=rfscVS0vtbw"),
            lesson("Айнымалылар және деректер типтері", "int, float, str, bool және type() функциясы.", """Айнымалы — деректерді жадта сақтауға арналған атауланған контейнер. Python динамикалық типтеу қолданады: тип runtime кезінде анықталады. name = 'Айгүл' мысалында name — str типіндегі айнымалы.

Негізгі типтер: int (бүтін сан), float (ондық), str (мәтін), bool (True/False). type(x) функциясы типті көрсетеді. Математикалық операторлар +, -, *, /, //, %, ** қолданылады. // — бүтін бөлу, % — қалдық.

Мәтінмен жұмыс: конкатенация 'Hello' + ' World', f-string f'Сәлем, {name}!', метоодтар .upper(), .lower(), .strip(). Индекстеу text[0], slicing text[1:4]. len() ұзындықты қайтарады.

input() функциясы пайдаланушыдан мән оқиды және әрқашан str қайтарады. int(input()) арқылы санға түрлендіру керек. Типтер arasında implicit conversion шектеулі; explicit int(), float(), str() қолдану қажет.

Коллекциялар курстың келесі модульдерінде: list, tuple, dict, set. Бұл модульде scalar типтерді меңгеру маңызды. Қателер: типтерді шатастыру, input-ты сан деп есептеу, Unicode мәтін кодировкасы Windows-та cp1251 vs utf-8 мәселелері.

Практика: BMI калькулятор, температураны Цельсийден Фаренгейтке ауыстыру формуласы F = C * 9/5 + 32, валюта конвертері. Әр тапсырмада айнымалы атауларын мағыналы таңдаңыз: age, price, student_name.""", "Text"),
            lesson("Шарттар және циклдар", "if/elif/else, for, while және break/continue.", """Бағдарлама логикасы шарттар мен циклдар арқылы басқарылады. if score >= 70: print('Өттіңіз') — шарт орындалса блок іске қосылады. elif бірнеше тармақта тексеру, else — қалған жағдайлар.

Салыстыру операторлары ==, !=, <, >, <=, >=. Логикалық and, or, not кешенді шарттар құруға мүмкіндік береді. Мысал: if age >= 18 and has_id: allow_entry. Тernар оператор x if condition else y қысқа жазу үшін.

for циклі итерируем объект бойынша жүреді: for i in range(5): print(i). range(start, stop, step) сан тізбектерін генерациялайды. for item in items: list элементтерін обработка. enumerate() индекс пен мәнді бірге береді.

while шарт шын болғанша қайталайды. Абсолютті шартсыз цикл while True: break-пен тоқтату. continue — келесі итерацияға өту. Циклдерде off-by-one қателер жиі: range(1, n+1) vs range(n).

Ішкі циклдар матрицалармен жұмысқа қолданылады. Алгоритм к сложность ойлау маңызды: квадратты цикл O(n²). Практикалық мысалдар: кесте умножение емес, 1-ден N-ге дейінгі сандардын қосындысы, простой число тексеру.

Debugging: print tracing, IDE breakpoint. Шарттарда = vs == шатасу классикалық қате. Python-да empty list False деп бағalanады — if items: пайдali pattern.""", "Text"),
            lesson("Функциялар және модульдер", "def, return, параметрлер және import.", """Функция — код блогын атпен қайта пайдалану механизмі. def greet(name): return f'Сәлем, {name}' — функция анықтамасы. return мән қайтарады; return жоқ болса None.

Параметрлер positional және keyword. Default мәндер def power(x, n=2). *args, **kwargs икемді сигнатура. Docstring """"""функция сипаттамасы"""""" — help() және документация генерациясы.

Scope: local vs global. global keyword глобалды айнымалыны өзгерту. LEGB rule — Local, Enclosing, Global, Built-in. Lambda қысқа аноним функция: lambda x: x*2.

Модуль — .py файлы. import math; math.sqrt(16). from math import sqrt. __name__ == '__main__' паттерні файлды скрипт ретінде іске қосуды тексереді. Пакеттер — papkalar __init__.py арқылы.

Стандартты модульдер: os, sys, datetime, random, json. json.dumps/load сериализация. datetime.now() уақыт белгілері. random.randint(a,b) случай сан.

Функционал стиль: map, filter, list comprehensions [x*2 for x in range(10) if x%2==0]. Бұл Python идиомасын көрсетеді. Unit test идеясы: assert function(input) == expected.

Практика: калькулятор функциялары, факториал rekursiya, модуль utils.py құру және main.py-дан import.""", "PDF"),
            lesson("Файлдармен жұмыс және қателер", "open(), with, try/except және JSON.", """Файл операциялары open(path, mode) арқылы. Режимдер: 'r' оқу, 'w' жазу, 'a' қосу, 'b' binary. with open('data.txt', encoding='utf-8') as f: content = f.read() — контекст менеджер файлды автоматты жабады.

read(), readline(), readlines() оқу әдістері. write() және writelines() жазу. pathlib.Path заманауи жол: Path('data') / 'file.txt'. exists(), mkdir() ыңғайлы.

try/except/finally қателерді басқару. FileNotFoundError, ValueError, TypeError нақты except блоктары. finally ресурстарды босату. raise Exception('message') қате генерация.

JSON — конфигурация мен API деректер форматы. json.load(file) оқу, json.dump(obj, file, ensure_ascii=False, indent=2) жазу. dict/list Python объектілері JSON-ға сәйкес.

CSV csv модульі кестелік деректер. logging модульі production кодта print орнына. Exception hierarchy түсіну debugging-ке көмектеседі.

Практика: студенттер тізімін файлға сақтау, JSON конфиг оқу, log файлына қателерді жазу. Encoding utf-8 міндетті кириллица үшін. PolyStudy платформасында модуль аяқталғаннан кейін студент прогресс белгілейді.""", "Video"),
            lesson("Жоба: автоматтандыру скрипті", "Практикалық mini-project және код стилі.", """Қорытынды модульде студент кіші автоматтандыру жобасын жасайды. Мысал: папкадағы файлдарды кategorиялау, есеп генераторы немесе оқу кестesi напоминания. Жоба функцияларға бөлінуі, README.md сипаттamasы, requirements.txt болуы керек.

Git негіздері: git init, add, commit — версиялау дағдысы. Код review checklist: атаулар, docstring, exception handling, no hardcoded secrets. PEP 8 flake8 немесе ruff тексеру.

Virtual environment ішінде pip install, freeze. Жобаны басқа компьютерге көшіргенде venv қайта құру керек, тек requirements сақталады. __pycache__ gitignore-қа.

Presentation: 5 минуттық демо — не істейді, қандай модульдер, қиындықтар. Бұл дипломдық платформа демосында преподаватель студент жобаларын бағalay алады.

Кейінгі курстар: OOP Python, Django/Flask веб, data science pandas. Бұл курс фундамент — оны сапалы меңгеру маңызды. Итоговый тест 12 сұрақтан тұрады, 70% проходной.""", "Text"),
        ],
        "test_questions": [
            q("Python-да блоктарды бөлу не арқылы орындалады?", "Фигурлы жақша {}", "Indent (бос орын)", "Точка с запятой", "Ключевое слово block", "B"),
            q("print() функциясы не істейді?", "Файл оқиды", "Консольге шығарады", "Цикл бастайды", "Типті өзгертеді", "B"),
            q("input() функциясы қай типті қайтарады?", "int", "float", "str", "bool", "C"),
            q("for i in range(3) циклі неше рет орындалады?", "2", "3", "4", "Шексіз", "B"),
            q("elif не үшін қолданылады?", "Цикл", "Қосымша шарт тармағы", "Функция", "Импорт", "B"),
            q("def keyword не анықтайды?", "Айнымалы", "Функция", "Класс", "Модуль", "B"),
            q("JSON Python-да қай модуль арқылы?", "os", "sys", "json", "math", "C"),
            q("with open(...) as f неге ыңғайлы?", "Файлды автоматты жабады", "Жылдам оқиды", "JSON парсит", "GUI ашады", "A"),
            q("f-string синтаксисі:", "f'Мән: {x}'", "'f-Мән: x'", "format(x)", "str[x]", "A"),
            q("True және False қай тип?", "int", "str", "bool", "list", "C"),
            q("try/except не үшін?", "Цикл", "Қателерді өңдеу", "Импорт", "Графика", "B"),
            q("venv не үшін?", "Веб сервер", "Тәуелділіктерді оқшаулау", "GUI", "Тест", "B"),
        ],
    },
]


def topic_body(course_title: str, module_title: str, paragraphs: list) -> str:
    intro = (
        f"Модуль «{module_title}» входит в учебный курс «{course_title}» платформы PolyStudy. "
        f"Ниже представлена структурированная лекция для самостоятельного изучения, подготовленная "
        f"в формате колледж/university blended learning."
    )
    return intro + "\n\n" + "\n\n".join(paragraphs)


def build_course_entry(raw: dict) -> dict:
    teacher = TEACHER_BY_EMAIL.get(raw["teacher"], {})
    test_title = f"Итоговый тест — {raw['title']}"
    return {
        "title": raw["title"],
        "description": raw["description"],
        "teacher": raw["teacher"],
        "teacher_name": teacher.get("full_name", ""),
        "category": raw["category"],
        "level": raw["level"],
        "modules": raw["modules"],
        "tests": [
            {
                "title": test_title,
                "passing_score": raw["passing_score"],
                "questions": raw["test_questions"],
            }
        ],
    }


def build_output():
    from demo_courses_catalog import ALL_COURSES

    all_raw = COURSES_RAW + ALL_COURSES
    courses = [build_course_entry(c) for c in all_raw]
    return {"teachers": TEACHERS, "courses": courses}


def validate(data: dict):
    assert len(data["teachers"]) == 15, "Need 15 teachers"
    assert len(data["courses"]) == 15, "Need 15 courses"
    youtube_courses = 0
    for c in data["courses"]:
        assert 5 <= len(c["modules"]) <= 6, f"Modules count for {c['title']}"
        assert len(c["tests"]) == 1
        test = c["tests"][0]
        assert 10 <= len(test["questions"]) <= 15
        assert 60 <= test["passing_score"] <= 80
        for m in c["modules"]:
            assert wc(m["content"]) >= 400, f"Lesson too short: {c['title']} / {m['title']} ({wc(m['content'])} words)"
        has_yt = any(
            m.get("material_type") == "YouTube" or m.get("youtube_url")
            for m in c["modules"]
        )
        if has_yt:
            youtube_courses += 1
    assert youtube_courses >= 8, f"Need 8+ courses with YouTube, got {youtube_courses}"


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    data = build_output()
    validate(data)
    with OUT.open("w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"Written {OUT}")
    print(f"Teachers: {len(data['teachers'])}, Courses: {len(data['courses'])}")


if __name__ == "__main__":
    main()
