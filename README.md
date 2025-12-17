# CBSE Class XI Report Card Management System

A comprehensive web-based application built with Python, Streamlit, Pandas, and FPDF2 for managing CBSE Class XI report cards. The system allows teachers to input student information, enter marks for various subjects, calculate grades according to CBSE standards, and export reports in PDF and Excel formats.

## Features

- **Dynamic Subject Configuration**: Choose from predefined streams (PCMC, PCMB, Commerce, Arts) or enter custom subjects
- **Smart Marks Entry**: Separate inputs for Theory and Practical/Internal components with real-time validation
- **CBSE Logic Engine**: Calculates total per subject, aggregate percentage, and CBSE 8-point grading scale (A1 to E)
- **Pass/Fail Logic**: Students must score ≥33% in both Theory and Practical components independently to pass
- **Live Preview**: Displays formatted results table on the web interface
- **PDF Export**: Generates professional report cards with school header and signatures
- **Excel Export**: Downloads data as .xlsx file with separate sheets for report and summary

## Technical Stack

- **Backend/Server**: Python with Streamlit for the web UI
- **Data Handling**: Pandas for processing marks and generating Excel files
- **PDF Engine**: FPDF2 for high-quality, formatted PDF documents
- **Frontend**: Streamlit components for a clean, modern web interface

## Installation

1. Clone the repository
2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
streamlit run app.py
```

Then navigate to `http://localhost:8501` in your web browser.

### Steps to Generate a Report Card:
1. Enter student name and roll number
2. Select the stream (PCMC, PCMB, Commerce, Arts) or choose "Enter Custom Subjects"
3. If using custom subjects, specify the number of subjects and their names
4. Enter marks for each subject (Theory and Practical/Internal separately)
5. Click "Generate Report Card" to see results
6. Download the report in PDF or Excel format

## Code Structure

- `app.py`: Main application file containing the `ReportCardGenerator` class
- `requirements.txt`: Lists all required Python packages
- `README.md`: Documentation file

## Core Functions

- `calculate_cbse_grade(score)`: Maps percentages to CBSE grades (A1 to E)
- `calculate_subject_total(theory, practical, subject)`: Calculates total marks and determines pass/fail status
- `generate_report_card_data(...)`: Processes input data and generates structured report data
- `generate_pdf(report_data)`: Creates PDF report card with professional formatting

## CBSE Grading Scale

- A1: 91-100%
- A2: 81-90%
- B1: 71-80%
- B2: 61-70%
- C1: 51-60%
- C2: 41-50%
- D: 33-40%
- E: Below 33%

## Pass/Fail Criteria

A student must score ≥33% in both Theory and Practical components independently to pass a subject.

## PDF Report Features

- Professional school header
- Organized table of subjects and marks
- Overall summary and percentage
- Signature section at the bottom
- Proper formatting with borders and colors

## Excel Report Features

- Detailed report card on one sheet
- Summary information on a separate sheet
- Proper formatting and organization