-- Облік книжок кафедральної бібліотеки (SQLite)
PRAGMA foreign_keys = ON;

CREATE TABLE knyzhky (
    id     INTEGER PRIMARY KEY,
    nazva  TEXT NOT NULL,
    avtor  TEXT NOT NULL,
    rik    INTEGER CHECK (rik BETWEEN 1500 AND 2100)
);

CREATE TABLE chytachi (
    id   INTEGER PRIMARY KEY,
    pib  TEXT NOT NULL UNIQUE
);

CREATE TABLE vydachi (
    id               INTEGER PRIMARY KEY,
    knyzhka_id       INTEGER NOT NULL REFERENCES knyzhky(id),
    chytach_id       INTEGER NOT NULL REFERENCES chytachi(id),
    data_vydachi     TEXT NOT NULL DEFAULT (date('now')),
    data_povernennia TEXT            -- NULL = книжка ще на руках
);

-- ТРИГЕР: не дає видати книжку, яка ще не повернена
CREATE TRIGGER ne_vydavaty_vydanu
BEFORE INSERT ON vydachi
WHEN EXISTS (SELECT 1 FROM vydachi
             WHERE knyzhka_id = NEW.knyzhka_id
               AND data_povernennia IS NULL)
BEGIN
    SELECT RAISE(ABORT, 'Ця книжка вже видана і ще не повернена');
END;

-- ПРЕДСТАВЛЕННЯ: поточний стан кожної книжки
CREATE VIEW stan_knyzhok AS
SELECT k.id,
       k.nazva,
       k.avtor,
       CASE WHEN v.id IS NULL THEN 'на полиці'
            ELSE 'у читача: ' || c.pib END AS stan
FROM knyzhky k
LEFT JOIN vydachi v  ON v.knyzhka_id = k.id AND v.data_povernennia IS NULL
LEFT JOIN chytachi c ON c.id = v.chytach_id;

INSERT INTO knyzhky (nazva, avtor, rik) VALUES
    ('Python для аналізу даних', 'Маккінні', 2022),
    ('Алгоритми', 'Кормен', 2009),
    ('Чистий код', 'Мартін', 2008);
INSERT INTO chytachi (pib) VALUES ('Коваленко Олена'), ('Шевченко Ігор');
INSERT INTO vydachi (knyzhka_id, chytach_id, data_vydachi) VALUES (2, 1, '2026-12-01');
