# Student Grade Calculator
from pyscript import display, document

def student_grade_calculator(e):
    result_element = document.getElementById('grade_result')
    result_element.innerHTML = ""

    # Student Details
    first_name = document.getElementById('student_firstname').value
    last_name = document.getElementById('student_lastname').value
    full_name = f"{first_name} {last_name}"

    # Grades
    sci = float(document.getElementById('SCI').value)
    math = float(document.getElementById('MATH').value)
    eng = float(document.getElementById('ENG').value)
    fil = float(document.getElementById('FIL').value)
    ict = float(document.getElementById('ICT').value)
    pe = float(document.getElementById('PE').value)

    # Compute General Weighted Average
    gwa = (sci + math + eng + fil + ict + pe) / 6

    # Check pass/fail
    if gwa > 74:
        status = "PASSED"
    else:
        status = "FAILED"

    # Display result in the webpage
    summary = f"""
    👤 <b>Name:</b> {full_name}<br>
    💯 <b>General Weighted Average:</b> {gwa:.2f}<br>
    📌 <b>Status:</b> {status}
    """

    result_element.innerHTML = summary
