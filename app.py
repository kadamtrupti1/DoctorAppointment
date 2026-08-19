import streamlit as st
from datetime import date, time
import mysql.connector


# ---------------- DATABASE CONNECTION ----------------
def get_connection():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="YOUR_MYSQL_PASSWORD",
        database="doctor_appointment",
        port=3306
    )


# ---------------- PAGE CONFIGURATION ----------------
st.set_page_config(
    page_title="Doctor Appointment",
    page_icon="🏥",
    layout="centered"
)

st.title("🏥 Siddheshwar Hospital")
st.subheader("Doctor Appointment Form")

st.write("Please enter patient details to book an appointment.")

# ---------------- APPOINTMENT FORM ----------------
with st.form("appointment_form"):

    name = st.text_input("Patient Name")

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=100,
        value=18
    )

    gender = st.selectbox(
        "Gender",
        ["Male", "Female", "Other"]
    )

    phone = st.text_input("Phone Number")

    problem = st.text_area(
        "Describe Your Problem"
    )

    doctor = st.selectbox(
        "Select Doctor",
        ["Dr. Smith", "Dr. John", "Dr. Alice"]
    )

    appointment_date = st.date_input(
        "Appointment Date",
        min_value=date.today()
    )

    appointment_time = st.time_input(
        "Appointment Time",
        value=time(11, 0)
    )

    submitted = st.form_submit_button(
        "Book Appointment"
    )


# ---------------- SAVE DATA ----------------
if submitted:

    if not name or not phone or not problem:
        st.error("Please fill all required fields.")

    elif len(phone) != 10 or not phone.isdigit():
        st.error("Please enter a valid 10-digit phone number.")

    else:

        try:
            connection = get_connection()
            cursor = connection.cursor()

            query = """
                INSERT INTO appointments
                (
                    patient_name,
                    doctor_name,
                    appointment_date,
                    appointment_time,
                    reason,
                    status
                )
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                name,
                doctor,
                appointment_date,
                appointment_time,
                problem,
                "Booked"
            )

            cursor.execute(query, values)
            connection.commit()

            cursor.close()
            connection.close()

            st.success("✅ Appointment Booked Successfully!")

            st.write("### Appointment Details")
            st.write("**Patient Name:**", name)
            st.write("**Age:**", age)
            st.write("**Gender:**", gender)
            st.write("**Phone:**", phone)
            st.write("**Doctor:**", doctor)
            st.write("**Date:**", appointment_date)
            st.write("**Time:**", appointment_time)
            st.write("**Problem:**", problem)

        except mysql.connector.Error as error:
            st.error(f"Database Error: {error}")
