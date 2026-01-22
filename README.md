# Grade Calculator

A Streamlit web app to calculate weighted GPA and track assignments across multiple courses.

## Features

- **Weighted Grade Calculation**: Calculate course averages with custom assignment weights
- **Multiple Courses**: Track grades across all your classes
- **GPA Calculation**: Compute weighted GPA based on credit hours
- **Letter Grades**: Automatic conversion from percentage to letter grade (A+ to F)
- **Interactive UI**: Add courses and assignments through the sidebar

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/grade_calculator.git
   cd grade_calculator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   streamlit run grade_calculator.py
   ```

## Usage

1. Use the sidebar to add new courses with credit hours
2. Add assignments with scores and weights
3. View your calculated grades and GPA in the main panel

## Requirements

- Python 3.7+
- pandas
- streamlit
