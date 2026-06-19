-- =============================================================================
-- PolyStudy — обновление существующих демо-данных (без новых записей)
-- Задача 1: обложки курсов (15 UPDATE)
-- Задача 2: YouTube — все 13 модулей проверены, embed работает (UPDATE не требуется)
--
-- Соответствие схеме PolyStudy:
--   cover_image_url  ->  колонка courses.cover_image
--   modules          ->  таблица lessons
-- =============================================================================

-- -----------------------------------------------------------------------------
-- ЗАДАЧА 1: ОБЛОЖКИ КУРСОВ (Unsplash, JPG 1280×720, прямые URL)
-- -----------------------------------------------------------------------------

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1526379095098-d400fd0bf935?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 201; -- Python Programming

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 202; -- Web Development

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1461749280684-dccba630e2f6?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 203; -- HTML & CSS

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1627398242454-45a1465c2479?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 204; -- JavaScript

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1544383835-bda2bc66a55d?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 205; -- SQL Databases

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 206; -- Cybersecurity

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1558494949-ef010cbdcc31?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 207; -- Networking Fundamentals

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1677442136019-21780ecad995?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 208; -- Artificial Intelligence

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1555949963-aa79dcee981c?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 209; -- Machine Learning

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1512941937669-90a1b58e7e9c?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 210; -- Mobile Development

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1561070791-2526d30994b5?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 211; -- UI/UX Design

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1626785774573-4b799315345d?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 212; -- Graphic Design

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 213; -- Photography

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1574717024653-61fd2cf4d44d?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 214; -- Video Editing

UPDATE courses
SET cover_image = 'https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=1280&h=720&fit=crop&auto=format&q=80'
WHERE id = 215; -- Cloud Computing

-- -----------------------------------------------------------------------------
-- ЗАДАЧА 2: YOUTUBE (таблица lessons, id модулей 1001–1090)
-- Проверка embed https://www.youtube.com/embed/{id} — все 13 ссылок: HTTP 200
-- Замена не требуется. Список рабочих модулей:
--
-- 1001 | Python Programming      | https://www.youtube.com/watch?v=rfscVS0vtbw  (freeCodeCamp)
-- 1007 | Web Development         | https://www.youtube.com/watch?v=G3e-cpL7ofc  (freeCodeCamp)
-- 1013 | HTML & CSS              | https://www.youtube.com/watch?v=qz0aDgRhTkI
-- 1019 | JavaScript              | https://www.youtube.com/watch?v=PkZNo7MFNFg  (freeCodeCamp)
-- 1025 | SQL Databases           | https://www.youtube.com/watch?v=HXV3zeQKqGY  (freeCodeCamp)
-- 1031 | Cybersecurity           | https://www.youtube.com/watch?v=inWWhr5tnEA
-- 1037 | Networking Fundamentals | https://www.youtube.com/watch?v=qiQR5rTSshw
-- 1043 | Artificial Intelligence | https://www.youtube.com/watch?v=ad79nYk2keg
-- 1049 | Machine Learning        | https://www.youtube.com/watch?v=ukzFI-9rQD8
-- 1055 | Mobile Development      | https://www.youtube.com/watch?v=VozPNrt-LfE
-- 1061 | UI/UX Design            | https://www.youtube.com/watch?v=c9WgN0ZHTuk
-- 1081 | Video Editing           | https://www.youtube.com/watch?v=HlsjY-miFtI
-- 1085 | Cloud Computing         | https://www.youtube.com/watch?v=18ECWRtl2KA
-- -----------------------------------------------------------------------------
