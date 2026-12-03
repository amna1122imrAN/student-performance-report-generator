
import streamlit as st
import pandas as pd

# -------------------------------
# 1. Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Student Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# -------------------------------
# 2. Dashboard Heading
# -------------------------------
st.title("📊 Student Performance Analytics")
st.write(
    "A professional dashboard for analyzing "
    "student academic performance."
)

st.divider()

# -------------------------------
# 3. Sample Dataset
# -------------------------------
sample_data = {
    "Student": [
        "Ali", "Sara", "Ahmed", "Ayesha",
        "Usman", "Fatima", "Hassan", "Amna"
    ],
    "Marks": [85, 92, 67, 95, 72, 88, 76, 90],
    "Attendance": [90, 95, 80, 98, 75, 92, 85, 96]
}

sample_df = pd.DataFrame(sample_data)

# -------------------------------
# 4. Upload CSV File
# -------------------------------
st.header("Upload Student Dataset")

uploaded_file = st.file_uploader(
    "Upload your CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    try:
        df = pd.read_csv(uploaded_file)
        st.success("File uploaded successfully!")
    except Exception as e:
        st.error(f"Unable to read file: {e}")
        st.stop()
else:
    df = sample_df.copy()
    st.info("Showing sample student data.")

# -------------------------------
# 5. Data Validation
# -------------------------------
required_columns = [
    "Student", "Marks", "Attendance"
]

if not all(column in df.columns for column in required_columns):
    st.error(
        "Your CSV must contain these columns: "
        "Student, Marks, Attendance"
    )
    st.stop()

df = df[required_columns].copy()

df["Marks"] = pd.to_numeric(df["Marks"], errors="coerce")
df["Attendance"] = pd.to_numeric(
    df["Attendance"], errors="coerce"
)

df = df.dropna()

if df.empty:
    st.error("No valid student records found.")
    st.stop()

if not df["Marks"].between(0, 100).all():
    st.error("Marks must be between 0 and 100.")
    st.stop()

if not df["Attendance"].between(0, 100).all():
    st.error("Attendance must be between 0 and 100.")
    st.stop()

# -------------------------------
# 6. Grade Calculation
# -------------------------------
def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    else:
        return "Needs Improvement"

df["Grade"] = df["Marks"].apply(calculate_grade)

# -------------------------------
# 7. Performance Metrics
# -------------------------------
st.header("Performance Overview")

total_students = len(df)
average_marks = df["Marks"].mean()
highest_marks = df["Marks"].max()
lowest_marks = df["Marks"].min()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("Average Marks", f"{average_marks:.2f}")
col3.metric("Highest Marks", highest_marks)
col4.metric("Lowest Marks", lowest_marks)

st.divider()

# -------------------------------
# 8. Performance Charts
# -------------------------------
st.header("Student Performance Chart")

st.bar_chart(
    df.set_index("Student")["Marks"]
)

st.header("Attendance Analysis")

st.line_chart(
    df.set_index("Student")["Attendance"]
)

# -------------------------------
# 9. Grade Distribution
# -------------------------------
st.header("Grade Distribution")

grade_counts = df["Grade"].value_counts()

st.bar_chart(grade_counts)

# -------------------------------
# 10. Student Report Table
# -------------------------------
st.header("Complete Student Report")

st.dataframe(
    df,
    use_container_width=True
)

# -------------------------------
# 11. Automated Summary
# -------------------------------
st.header("Analysis Summary")

st.write(f"Total Students: {total_students}")
st.write(f"Average Marks: {average_marks:.2f}")
st.write(f"Highest Marks: {highest_marks}")
st.write(f"Lowest Marks: {lowest_marks}")

# -------------------------------
# 12. Download Report
# -------------------------------
csv_file = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Student Report",
    data=csv_file,
    file_name="student_report.csv",
    mime="text/csv"
)

# -------------------------------
# 13. Footer
# -------------------------------
st.divider()

st.caption(
    "Developed using Python, Pandas and Streamlit."
)

st.success("Dashboard is running successfully!")
