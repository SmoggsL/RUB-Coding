# Technische Informatik 1 – Aufgabe 2: Sortieren nach Studienfächern

# (Nachname, Vorname, Matrikelnummer, Studienfach)
studenten_list_orig = [
    ('Mueller', 'Thomas', 172492742, 'Informatik'),
    ('Mueller', 'Anna', 172492743, 'Informatik'),
    ('Schmidt', 'Anna', 183756901, 'Elektrotechnik'),
    ('Schmidt', 'Anna', 183756902, 'Elektrotechnik'),
    ('Weber', 'Michael', 192837465, 'Mathematik'),
    ('Weber', 'Michael', 192837466, 'Mathematik'),
    ('Fischer', 'Laura', 201234567, 'Informatik'),
    ('Meyer', 'David', 210987654, 'Elektrotechnik'),
    ('Wagner', 'Sophie', 220123456, 'Mathematik'),
    ('Becker', 'Markus', 231234567, 'Informatik'),
    ('Schulz', 'Julia', 240987654, 'Elektrotechnik'),
    ('Hoffmann', 'Felix', 250123456, 'Mathematik'),
    ('Schaefer', 'Lisa', 261234567, 'Informatik'),
    ('Koch', 'Daniel', 270987654, 'Elektrotechnik'),
    ('Bauer', 'Sarah', 280123456, 'Mathematik'),
    ('Richter', 'Lukas', 291234567, 'Informatik'),
    ('Klein', 'Emma', 301234567, 'Elektrotechnik'),
    ('Wolf', 'Jonas', 310987654, 'Mathematik'),
    ('Schroeder', 'Lena', 320123456, 'Informatik'),
    ('Neumann', 'Tim', 331234567, 'Elektrotechnik'),
    ('Schwarz', 'Sophia', 340987654, 'Mathematik'),
    ('Zimmermann', 'Niklas', 350123456, 'Informatik'),
    ('Braun', 'Lea', 361234567, 'Elektrotechnik'),
    ('Krueger', 'Finn', 370987654, 'Mathematik'),
    ('Hartmann', 'Mia', 380123456, 'Informatik'),
    ('Lange', 'Paul', 391234567, 'Elektrotechnik'),
    ('Schmitt', 'Hannah', 401234567, 'Mathematik'),
    ('Werner', 'Max', 410987654, 'Informatik'),
    ('Meier', 'Emilia', 420123456, 'Elektrotechnik'),
    ('Schmitz', 'Ben', 431234567, 'Mathematik'),
    ('Krause', 'Lara', 440987654, 'Informatik'),
    ('Lehmann', 'Noah', 451234567, 'Elektrotechnik'),
    ('Maier', 'Amelie', 460987654, 'Mathematik'),
    ('Koehler', 'Elias', 470123456, 'Informatik'),
    ('Huber', 'Leonie', 481234567, 'Elektrotechnik'),
    ('Walter', 'Louis', 490987654, 'Mathematik'),
    ('Peters', 'Marie', 501234567, 'Informatik'),
    ('Fuchs', 'Leon', 510987654, 'Elektrotechnik'),
    ('Scholz', 'Johanna', 520123456, 'Mathematik'),
    ('Kaiser', 'Benjamin', 531234567, 'Informatik'),
    ('Berger', 'Alina', 540987654, 'Elektrotechnik'),
    ('Winkler', 'Philipp', 550123456, 'Mathematik'),
    ('Frank', 'Clara', 561234567, 'Informatik'),
    ('Roth', 'Simon', 570987654, 'Elektrotechnik'),
    ('Engel', 'Lina', 580123456, 'Mathematik'),
    ('Ludwig', 'Jan', 591234567, 'Informatik'),
    ('Vogt', 'Nele', 601234567, 'Elektrotechnik'),
    ('Lorenz', 'Moritz', 610987654, 'Mathematik'),
    ('Baumann', 'Lilli', 620123456, 'Informatik'),
    ('Heinrich', 'Fabian', 631234567, 'Elektrotechnik'),
]


def student_greater_than(student1, student2):
    # TODO 1: Vergleichen Sie die Studienfächer (Index 3).
    # Sind sie unterschiedlich, geben Sie zurück, ob das erste
    # Studienfach alphabetisch nach dem zweiten steht (Operator >).
    # Nur bei Gleichstand mit dem nächsten Kriterium fortfahren.

    # TODO 2: Vergleichen Sie die Nachnamen (Index 0).
    # TODO 3: Vergleichen Sie bei Gleichstand die Vornamen (Index 1).
    # TODO 4: Vergleichen Sie zuletzt die Matrikelnummern (Index 2).
    # Bei vollständig gleichen Schlüsseln muss False zurückgegeben werden.
    raise NotImplementedError("Vergleich implementieren")


def sort_students(studenten):
    arr = studenten.copy()
    # TODO 5: Adaptieren Sie einen Sortieralgorithmus aus der Großübung.
    # Empfehlung: Insertion Sort. Verwenden Sie beim Vergleich
    # student_greater_than(a, b) anstelle von a > b.
    # Vertauschen Sie stets die vollständigen Tupel, nicht einzelne Felder.
    # Verwenden Sie weder sorted() noch .sort().
    raise NotImplementedError("Sortieralgorithmus implementieren")
    return arr


def main():
    print("Unsortierte Studentenliste:")
    for student in studenten_list_orig:
        print(student)
    result = sort_students(studenten_list_orig)
    print("\nSortierte Studentenliste:")
    for student in result:
        print(student)
    # Vorgegebene Tests – nicht verändern.
    from collections import Counter
    assert Counter(result) == Counter(studenten_list_orig), "Einträge fehlen oder wurden verändert"
    def key(s):
        return (s[3], s[0], s[1], s[2])
    assert all(key(a) <= key(b) for a, b in zip(result, result[1:])), "Reihenfolge falsch"
    sample = [("Schmidt", "Anna", 12, "Informatik"),
              ("Schmidt", "Anna", 11, "Informatik")]
    assert sort_students(sample) == sample[::-1], "Matrikelnummer nicht berücksichtigt"
    print("Alle Tests bestanden.")


if __name__ == "__main__":
    main()
