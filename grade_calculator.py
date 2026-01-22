"""
Grade Calculator - Streamlit App
Calculate weighted GPA and track assignments across multiple courses.
"""

import streamlit as st
import pandas as pd

# Grade point mapping
GRADE_POINTS = {
    'A+': 4.0, 'A': 4.0, 'A-': 3.7,
    'B+': 3.3, 'B': 3.0, 'B-': 2.7,
    'C+': 2.3, 'C': 2.0, 'C-': 1.7,
    'D+': 1.3, 'D': 1.0, 'D-': 0.7,
    'F': 0.0
}


def score_to_letter(score):
    """Convert percentage score to letter grade."""
    if score >= 97: return 'A+'
    elif score >= 93: return 'A'
    elif score >= 90: return 'A-'
    elif score >= 87: return 'B+'
    elif score >= 83: return 'B'
    elif score >= 80: return 'B-'
    elif score >= 77: return 'C+'
    elif score >= 73: return 'C'
    elif score >= 70: return 'C-'
    elif score >= 67: return 'D+'
    elif score >= 63: return 'D'
    elif score >= 60: return 'D-'
    else: return 'F'


def calculate_course_grade(course_df):
    """Calculate weighted average for a course."""
    total_weight = course_df['Weight'].sum()
    if total_weight == 0:
        return 0
    weighted_sum = (course_df['Score'] * course_df['Weight']).sum()
    return weighted_sum / total_weight


def calculate_gpa(grades_df):
    """Calculate weighted GPA based on credit hours."""
    total_credits = grades_df['Credits'].sum()
    if total_credits == 0:
        return 0
    weighted_points = (grades_df['GPA Points'] * grades_df['Credits']).sum()
    return weighted_points / total_credits


# Page config
st.set_page_config(page_title="Grade Calculator", page_icon="📚", layout="wide")

# Title
st.title("📚 Grade Calculator")
st.write("Calculate your weighted GPA and track assignments across multiple courses.")

# Initialize session state
if 'courses' not in st.session_state:
    st.session_state.courses = {
        'Math 101': {'credits': 4},
        'English 101': {'credits': 3},
    }

if 'assignments' not in st.session_state:
    st.session_state.assignments = [
        ('Math 101', 'Homework 1', 95, 10),
        ('Math 101', 'Midterm', 82, 40),
        ('Math 101', 'Final', 78, 50),
        ('English 101', 'Essay 1', 90, 50),
        ('English 101', 'Final Paper', 88, 50),
    ]

# Sidebar - Add Course
st.sidebar.header("Add New Course")
new_course = st.sidebar.text_input("Course Name")
new_credits = st.sidebar.number_input("Credits", min_value=1, max_value=6, value=3)
if st.sidebar.button("Add Course"):
    if new_course and new_course not in st.session_state.courses:
        st.session_state.courses[new_course] = {'credits': new_credits}
        st.sidebar.success(f"Added {new_course}")
        st.rerun()

# Sidebar - Add Assignment
st.sidebar.header("Add New Assignment")
if st.session_state.courses:
    course_select = st.sidebar.selectbox("Course", list(st.session_state.courses.keys()))
    assignment_name = st.sidebar.text_input("Assignment Name")
    score = st.sidebar.number_input("Score (%)", min_value=0, max_value=100, value=85)
    weight = st.sidebar.number_input("Weight (%)", min_value=1, max_value=100, value=10)

    if st.sidebar.button("Add Assignment"):
        if assignment_name:
            st.session_state.assignments.append((course_select, assignment_name, score, weight))
            st.sidebar.success(f"Added {assignment_name}")
            st.rerun()

# Main content
col1, col2 = st.columns(2)

# Create DataFrame from assignments
df = pd.DataFrame(st.session_state.assignments, columns=['Course', 'Assignment', 'Score', 'Weight'])

with col1:
    st.subheader("All Assignments")
    if not df.empty:
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No assignments yet. Add some using the sidebar.")

# Calculate grades for each course
course_grades = []
for course, info in st.session_state.courses.items():
    course_df = df[df['Course'] == course]
    if len(course_df) > 0:
        avg = calculate_course_grade(course_df)
        letter = score_to_letter(avg)
        gpa = GRADE_POINTS[letter]
        course_grades.append({
            'Course': course,
            'Credits': info['credits'],
            'Average': round(avg, 2),
            'Letter': letter,
            'GPA Points': gpa
        })

with col2:
    st.subheader("Course Grades")
    if course_grades:
        grades_df = pd.DataFrame(course_grades)
        st.dataframe(grades_df, use_container_width=True)

        # Calculate and display GPA
        gpa = calculate_gpa(grades_df)
        total_credits = grades_df['Credits'].sum()

        st.divider()

        metric_col1, metric_col2 = st.columns(2)
        with metric_col1:
            st.metric("Total Credits", total_credits)
        with metric_col2:
            st.metric("Weighted GPA", f"{gpa:.2f}")
    else:
        st.info("Add assignments to see your grades.")

# Clear data button
st.divider()
if st.button("Clear All Data"):
    st.session_state.courses = {}
    st.session_state.assignments = []
    st.rerun()
