import streamlit as st
import functions_for_todo as functions

todos = functions.get_todos()

def add_todo():
    todo = st.session_state["new_todo"] + "\n"
    todos.append(todo)
    functions.write_todos(todos)



todos = functions.get_todos()

st.title("Todo App")
st.subheader("Whatsup guys.")
st.write("Here is a nice todo app for you")

for index, todo in enumerate(todos):
    checkbox = st.checkbox(todo, key=todo)
    if checkbox:
        todos.pop(index)
        functions.write_todos(todos)
        del st.session_state[todo]
        st.rerun()

st.text_input(label="", placeholder="Enter a new todo...",
              on_change=add_todo, key="new_todo")
