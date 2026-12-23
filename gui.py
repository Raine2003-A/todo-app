import time

import functions
import FreeSimpleGUI as sg

sg.theme("Black")

clock = sg.Text('', key="clock")
label = sg.Text("Type in a to-do")
input_box = sg.InputText(tooltip="Enter todo", key="todo")
add_button = sg.Button("Add")
list_box = sg.Listbox(values=functions.get_todos(), key="todos",
                      enable_events=True, size=[45,10])
edit_button = sg.Button("Edit")
complete_button = sg.Button("Complete")
exit_button = sg.Button("Exit")

window = sg.Window('My To-Do App',
                   layout=[[clock],
                           [label],
                           [input_box, add_button],
                           [list_box, edit_button, complete_button],
                           [exit_button]],
                   font=('Helvetica',20))
while True:
    event, values = window.read(timeout=500)

    if event == sg.WIN_CLOSED or event == 'Exit':
        break

    window["clock"].update(value=time.strftime("%b %d, %Y  %H:%M:%S"))
    print(1, event)
    print(2, values)
    match event:
        case 'Add':
            todos = functions.get_todos()
            new_todo = values['todo'] + "\n"
            todos.append(new_todo)
            functions.write_todos(todos)
            window['todos'].update(values=todos)
        case 'Edit':
            try:
                todo_to_edit = values['todos'][0].strip()
                new_todo = values['todo'].strip()

                todos =functions.get_todos()
                #remove newline for comparison
                todos=[todo.strip() for todo in todos]
                index = todos.index(todo_to_edit)
                todos[index] = new_todo
                todos=[todo+"\n" for todo in todos]
                functions.write_todos(todos)
                window['todos'].update(values=todos)
            except IndexError:
                sg.popup("Please select an item first.", font =("Helvetics",20))
        case "Complete":
            try:
                todo_to_complete = values['todos'][0]
                todos = functions.get_todos()
                todos.remove(todo_to_complete)
                functions.write_todos(todos)
                window['todos'].update(values=todos)
                window['todo'].update(value='')
            except IndexError:
                sg.popup("Please select an item first.", font =("Helvetics",20))
        case 'todos':
            window['todo'].update(value=values['todos'][0])

window.close()