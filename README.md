XML - Extensible markup language
XML -used to store and tranform data
Project structure
=================
Student_data/
│
├── backend.py
├── gui.py
├── students.xml

Internal flow
=============
gui.py
   ↓
calls backend.py functions
   ↓
backend.py modifies students.xml
   ↓
GUI displays results
