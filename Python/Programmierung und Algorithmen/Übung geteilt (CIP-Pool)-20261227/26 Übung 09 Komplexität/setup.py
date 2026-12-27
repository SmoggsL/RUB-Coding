"""
Setup-Skript für die Übung „Komplexität“
=======================================

Dieses Skript bereitet die Python-Umgebung vor, die zur Bearbeitung
der Programmieraufgaben benötigt wird.

Was macht dieses Skript?
------------------------
1. Es ermittelt das Verzeichnis, in dem sich dieses Skript befindet.

2. Es erstellt mithilfe des Python-Moduls 'venv' eine virtuelle
   Umgebung im Unterverzeichnis '.venv'.

3. Es ermittelt automatisch das verwendete Betriebssystem
   (Windows, Linux oder macOS), da sich der Pfad zum Python-Interpreter
   innerhalb der virtuellen Umgebung je nach Betriebssystem unterscheidet.

4. Es verwendet den Python-Interpreter der virtuellen Umgebung,
   um mithilfe des Paketmanagers 'pip' die benötigten Bibliotheken
   herunterzuladen und zu installieren:

   - NumPy:
     Bibliothek für numerische Berechnungen und die Verarbeitung
     numerischer Daten.

   - Matplotlib:
     Bibliothek zur grafischen Darstellung von Daten, beispielsweise
     zur Visualisierung der gemessenen Laufzeiten und des
     Speicherverbrauchs verschiedener Sortieralgorithmen.

Welche Python-Module werden hierfür verwendet?
----------------------------------------------
- pathlib: Betriebssystemunabhängige Verarbeitung von Dateipfaden.
- os:      Zugriff auf Informationen über das Betriebssystem.
- venv:    Erstellung virtueller Python-Umgebungen.
- subprocess: Ausführung externer Programme, in diesem Fall pip.

Alle vier Module sind Bestandteil der Python-Standardbibliothek
und müssen daher nicht separat installiert werden.

Wie wird dieses Skript verwendet?
---------------------------------
Führen Sie dieses Skript einmalig aus, bevor Sie mit der Bearbeitung
der Programmieraufgaben beginnen.

Wählen Sie anschließend in Ihrer Entwicklungsumgebung (IDE) den
Python-Interpreter aus dem neu erstellten Verzeichnis '.venv' aus.
Danach können Sie die Dateien 'aufgabe_1.py' und 'aufgabe_2.py'
wie gewöhnliche Python-Programme ausführen.

Voraussetzungen:
- Eine funktionsfähige Python-Installation mit venv-Unterstützung.
- Eine Internetverbindung zum Herunterladen der Bibliotheken.

Dieses Skript unterstützt Windows, Linux und macOS.
"""

import os
import venv
import subprocess
from pathlib import Path


# 1. Speicherort der virtuellen Umgebung bestimmen
venv_dir = Path(__file__).resolve().parent / ".venv"


# 2. Virtuelle Umgebung inklusive pip erstellen
print("Erstelle virtuelle Umgebung...")
venv.create(venv_dir, with_pip=True)


# 3. Pfad zum Python-Interpreter bestimmen
if os.name == "nt":
    # Windows
    python = venv_dir / "Scripts" / "python.exe"
else:
    # Linux und macOS
    python = venv_dir / "bin" / "python"


# 4. Benötigte Bibliotheken installieren
print("Installiere benötigte Pakete...")

subprocess.check_call([
    str(python),
    "-m",
    "pip",
    "install",
    "matplotlib",
    "numpy"
])


# 5. Installation abgeschlossen
print("Installation erfolgreich abgeschlossen!")
print("Python-Interpreter der virtuellen Umgebung:")
print(python)