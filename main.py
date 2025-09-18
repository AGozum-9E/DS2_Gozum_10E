# My Basic Personal Information
from pyscript import display, document

def collecting_data(e):
    document.getElementById('Div1').innerHTML = ""
    first= document.getElementById("Una").value #String
    age = document.getElementById("Pangalawa").value #Int
    school= document.getElementById("Pangatlo").value #String


    display(f'Name: {first}')
    display(f'Age: {age}')
    display(f'School: {school}')

    note_second = {first} is currently {age} years old and studies at {school}.
    This information was gathered through input fields and displayed using
    a multiline string in Python via PyScript.

    display(note_second)