import xml.etree.ElementTree as ET

XML_FILE = "students.xml"


# Add Student
def add_student(student_id, name, marks):

    tree = ET.parse(XML_FILE)
    root = tree.getroot()

    student = ET.Element("student")

    id_tag = ET.SubElement(student, "id")
    id_tag.text = student_id

    name_tag = ET.SubElement(student, "name")
    name_tag.text = name

    marks_tag = ET.SubElement(student, "marks")
    marks_tag.text = marks

    root.append(student)

    tree.write(XML_FILE)


# View Students
def view_students():

    tree = ET.parse(XML_FILE)
    root = tree.getroot()

    data = ""

    for student in root.findall("student"):

        student_id = student.find("id").text
        name = student.find("name").text
        marks = student.find("marks").text

        data += f"ID: {student_id}\n"
        data += f"Name: {name}\n"
        data += f"Marks: {marks}\n"
        data += "-------------------\n"

    return data


# Search Student
def search_student(student_id):

    tree = ET.parse(XML_FILE)
    root = tree.getroot()

    for student in root.findall("student"):

        current_id = student.find("id").text

        if current_id == student_id:

            name = student.find("name").text
            marks = student.find("marks").text

            return f"ID: {student_id}\nName: {name}\nMarks: {marks}"

    return "Student Not Found"


# Update Marks
def update_marks(student_id, new_marks):

    tree = ET.parse(XML_FILE)
    root = tree.getroot()

    for student in root.findall("student"):

        current_id = student.find("id").text

        if current_id == student_id:

            student.find("marks").text = new_marks

            tree.write(XML_FILE)

            return "Marks Updated"

    return "Student Not Found"


# Delete Student
def delete_student(student_id):

    tree = ET.parse(XML_FILE)
    root = tree.getroot()

    for student in root.findall("student"):

        current_id = student.find("id").text

        if current_id == student_id:

            root.remove(student)

            tree.write(XML_FILE)

            return "Student Deleted"

    return "Student Not Found"