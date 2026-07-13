import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Student Registration Form",
    page_icon="🎓",
    layout="centered"
)

# Title
st.title("🎓 Student Registration Form")

# Form
with st.form("registration_form"):

    student_name = st.text_input("Student Name")

    father_name = st.text_input("Father's Name")

    email = st.text_input("Email")

    mobile = st.text_input("Mobile Number")

    gender = st.radio(
        "Gender",
        ["Male", "Female", "Other"]
    )

    age = st.slider(
        "Age",
        min_value=15,
        max_value=30,
        value=18
    )

    course = st.selectbox(
        "Course",
        ["B.Tech", "BCA", "B.Sc", "MCA", "MBA"]
    )

    branch = st.selectbox(
        "Branch",
        [
            "Computer Science",
            "Information Technology",
            "Electronics",
            "Mechanical",
            "Civil"
        ]
    )

    semester = st.selectbox(
        "Semester",
        [1, 2, 3, 4, 5, 6, 7, 8]
    )

    address = st.text_area("Address")

    agree = st.checkbox(
        "I confirm that the above information is correct."
    )

    submit = st.form_submit_button("Register")

# Output
if submit:
    if agree:
        st.success("Registration Successful ✅")

        st.write("### Student Details")
        st.write("**Student Name:**", student_name)
        st.write("**Father's Name:**", father_name)
        st.write("**Email:**", email)
        st.write("**Mobile:**", mobile)
        st.write("**Gender:**", gender)
        st.write("**Age:**", age)
        st.write("**Course:**", course)
        st.write("**Branch:**", branch)
        st.write("**Semester:**", semester)
        st.write("**Address:**", address)
    else:
        st.error("Please confirm the information before submitting.") 