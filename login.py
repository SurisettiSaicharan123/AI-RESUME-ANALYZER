import streamlit as st
from auth import register_user, login_user


def login_page():

    tab1, tab2 = st.tabs(
        ["Login", "Sign Up"]
    )

    with tab1:

        email = st.text_input(
            "Email",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login"):

            user = login_user(
                email,
                password
            )

            if user:

                st.session_state.logged_in = True
                st.session_state.username = user[1]
                st.session_state.user_id = user[0]

                st.success("Login Successful")

                st.rerun()

            else:

                st.error("Invalid Email or Password")

    with tab2:

        username = st.text_input(
            "Username",
            key="signup_username"
        )

        email = st.text_input(
            "Email",
            key="signup_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )

        if st.button("Create Account"):

            success = register_user(
                username,
                email,
                password
            )

            if success:

                st.success("Account Created Successfully")

            else:

                st.error("Email already exists")