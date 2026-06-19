-- =============================================================================
-- PolyStudy — замена локальных demo.mp4 на YouTube (только UPDATE)
-- Таблица modules в ТЗ = lessons в схеме PolyStudy
-- Найдено 15 модулей с video_file = uploads/lessons/demo/*.mp4
-- =============================================================================

-- 1005 | Python Programming | Коллекции Python
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=t8pPdKYpowI',
    video_file = NULL
WHERE id = 1005;

-- 1011 | Web Development | Flask backend
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=Z1RJmh_OqeA',
    video_file = NULL
WHERE id = 1011;

-- 1017 | HTML & CSS | Flexbox layouts
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=JJSoEo8JSnc',
    video_file = NULL
WHERE id = 1017;

-- 1023 | JavaScript | Асинхронность (Promise, async/await)
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=PoRJizFvBd7',
    video_file = NULL
WHERE id = 1023;

-- 1029 | SQL Databases | Изменение данных (INSERT UPDATE DELETE)
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=HXV3zeQKqGY',
    video_file = NULL
WHERE id = 1029;

-- 1035 | Cybersecurity | Сетевая безопасность
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=inWWhr5tnEA',
    video_file = NULL
WHERE id = 1035;

-- 1041 | Networking Fundamentals | Коммутация и VLAN
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=qiQR5rTSshw',
    video_file = NULL
WHERE id = 1041;

-- 1047 | Artificial Intelligence | Neural networks intro
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=ad79nYk2keg',
    video_file = NULL
WHERE id = 1047;

-- 1053 | Machine Learning | Feature engineering
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=7ArmBVF2dCs',
    video_file = NULL
WHERE id = 1053;

-- 1059 | Mobile Development | React Native
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=VozPNrt-LfE',
    video_file = NULL
WHERE id = 1059;

-- 1065 | UI/UX Design | Usability testing
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=_Hp_dI0DzY4',
    video_file = NULL
WHERE id = 1065;

-- 1070 | Graphic Design | Figma basics
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=FTFaQWZBqQ8',
    video_file = NULL
WHERE id = 1070;

-- 1076 | Photography | RAW and Lightroom
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=hVu6A8wqU6s',
    video_file = NULL
WHERE id = 1076;

-- 1083 | Video Editing | Audio mix
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=HlsjY-miFtI',
    video_file = NULL
WHERE id = 1083;

-- 1089 | Cloud Computing | Kubernetes intro
UPDATE lessons
SET youtube_url = 'https://www.youtube.com/watch?v=2LaAJq1lB1Q',
    video_file = NULL
WHERE id = 1089;
