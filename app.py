
import streamlit as st
from database import add_user, get_user, get_managers
from employee_page import employee_dashboard
from manager_page import manager_dashboard


st.title("Leave Management System")

menu = ["Login", "Sign Up"]
choice = st.sidebar.selectbox("Menu", menu)

if choice == "Sign Up":
    st.subheader("Create Account")

    name = st.text_input("Full Name")
    email = st.text_input("Email")
    password = st.text_input("Password", type="password")
    role = st.selectbox("Role", ["Employee", "Manager"])

    manager_id = None
    if role == "Employee":
        managers = get_managers()
        manager_map = {name: id for id, name in managers}
        selected_manager = st.selectbox("Select Manager", list(manager_map.keys()))
        manager_id = manager_map[selected_manager]

    if st.button("Register"):
        try:
            add_user(name, email, password, role, manager_id)
            st.success("Account created! You can now log in.")
        except Exception as e:
            st.error(f"Error: {str(e)}")

elif choice == "Login":
    st.subheader("Login to Your Account")

    email = st.text_input("Email")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        user = get_user(email, password)
        if user:
            st.success(f"Welcome {user[1]}! You are logged in as {user[4]}")
            # Redirect based on role
            if user[4] == "Employee":
               employee_dashboard(user)
                # Placeholder
            else:
                manager_dashboard(user)
                # Placeholder
        else:
            st.error("Invalid credentials")
