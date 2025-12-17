import streamlit as st
import pandas as pd
from fpdf import FPDF
import os
from datetime import datetime

class ReportCardGenerator:
    def __init__(self):
        # Define subject configurations with max marks
        self.subject_configs = {
            "PCMC": ["Physics", "Chemistry", "Mathematics", "Computer Science", "English"],
            "PCMB": ["Physics", "Chemistry", "Biology", "Mathematics", "English"],
            "Commerce": ["Accountancy", "Business Studies", "Economics", "Mathematics", "English"],
            "Arts": ["History", "Political Science", "Sociology", "Psychology", "English"]
        }
        
        # Max marks configuration for subjects
        self.max_marks_config = {
            # Science subjects (Theory 70 + Practical 30)
            "Physics": {"theory_max": 70, "practical_max": 30},
            "Chemistry": {"theory_max": 70, "practical_max": 30},
            "Biology": {"theory_max": 70, "practical_max": 30},
            "Computer Science": {"theory_max": 70, "practical_max": 30},
            
            # Mathematics and English (Theory 80 + Internal 20)
            "Mathematics": {"theory_max": 80, "practical_max": 20},
            "English": {"theory_max": 80, "practical_max": 20},
            
            # Commerce subjects
            "Accountancy": {"theory_max": 80, "practical_max": 20},
            "Business Studies": {"theory_max": 80, "practical_max": 20},
            "Economics": {"theory_max": 80, "practical_max": 20},
            
            # Arts subjects
            "History": {"theory_max": 80, "practical_max": 20},
            "Political Science": {"theory_max": 80, "practical_max": 20},
            "Sociology": {"theory_max": 80, "practical_max": 20},
            "Psychology": {"theory_max": 80, "practical_max": 20}
        }

    def calculate_cbse_grade(self, score):
        """Calculate CBSE grade based on percentage"""
        percentage = (score / 90) * 100 if score <= 90 else (score / 100) * 100
        
        if percentage >= 91:
            return "A1"
        elif percentage >= 81:
            return "A2"
        elif percentage >= 71:
            return "B1"
        elif percentage >= 61:
            return "B2"
        elif percentage >= 51:
            return "C1"
        elif percentage >= 41:
            return "C2"
        elif percentage >= 33:
            return "D"
        else:
            return "E"

    def calculate_subject_total(self, theory, practical, subject):
        """Calculate total marks for a subject"""
        max_theory = self.max_marks_config[subject]["theory_max"]
        max_practical = self.max_marks_config[subject]["practical_max"]
        
        if theory > max_theory or practical > max_practical:
            return None, "Exceeds max marks"
        
        total = theory + practical
        max_total = max_theory + max_practical
        
        # Check pass/fail: both theory and practical must be >= 33% individually
        theory_percentage = (theory / max_theory) * 100 if max_theory > 0 else 0
        practical_percentage = (practical / max_practical) * 100 if max_practical > 0 else 0
        
        status = "Pass" if theory_percentage >= 33 and practical_percentage >= 33 else "Fail"
        
        return {
            "theory": theory,
            "practical": practical,
            "total": total,
            "max_total": max_total,
            "status": status,
            "percentage": (total / max_total) * 100 if max_total > 0 else 0
        }, None

    def generate_report_card_data(self, student_name, roll_number, stream, subjects_data):
        """Generate structured data for the report card"""
        results = []
        total_obtained = 0
        total_max = 0
        total_pass = 0
        total_fail = 0
        
        for subject, marks in subjects_data.items():
            theory = marks['theory']
            practical = marks['practical']
            
            subject_result, error = self.calculate_subject_total(theory, practical, subject)
            
            if error:
                st.error(f"Error in {subject}: {error}")
                continue
            
            grade = self.calculate_cbse_grade(subject_result['total'])
            
            results.append({
                "Subject": subject,
                "Theory": f"{theory}/{self.max_marks_config[subject]['theory_max']}",
                "Practical": f"{practical}/{self.max_marks_config[subject]['practical_max']}",
                "Total": f"{subject_result['total']}/{subject_result['max_total']}",
                "Percentage": round(subject_result['percentage'], 2),
                "Grade": grade,
                "Status": subject_result['status']
            })
            
            total_obtained += subject_result['total']
            total_max += subject_result['max_total']
            
            if subject_result['status'] == "Pass":
                total_pass += 1
            else:
                total_fail += 1
        
        overall_percentage = (total_obtained / total_max) * 100 if total_max > 0 else 0
        overall_status = "Pass" if total_fail == 0 else "Fail"
        
        return {
            "student_name": student_name,
            "roll_number": roll_number,
            "stream": stream,
            "subjects_data": results,
            "total_obtained": total_obtained,
            "total_max": total_max,
            "overall_percentage": round(overall_percentage, 2),
            "overall_status": overall_status,
            "pass_count": total_pass,
            "fail_count": total_fail
        }

class PDFReportCard(FPDF):
    def header(self):
        # School header
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'ABC PUBLIC SCHOOL', 0, 1, 'C')
        self.set_font('Arial', '', 12)
        self.cell(0, 6, 'New Delhi - 110001', 0, 1, 'C')
        self.ln(5)
        
        # Title
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'CLASS XI REPORT CARD', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        # Page footer
        self.set_y(-30)
        self.set_font('Arial', '', 10)
        self.cell(0, 10, '__________________', 0, 0, 'L')
        self.cell(0, 10, '__________________', 0, 0, 'R')
        self.ln(5)
        self.cell(0, 5, 'Principal Signatory', 0, 0, 'L')
        self.cell(0, 5, 'Date: ' + datetime.now().strftime('%d/%m/%Y'), 0, 0, 'R')

def generate_pdf(report_data):
    """Generate PDF report card"""
    pdf = PDFReportCard()
    pdf.add_page()
    
    # Student Information
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 8, f"Student Name: {report_data['student_name']}", 0, 1, 'L')
    pdf.cell(0, 8, f"Roll Number: {report_data['roll_number']}", 0, 1, 'L')
    pdf.cell(0, 8, f"Stream: {report_data['stream']}", 0, 1, 'L')
    pdf.ln(5)
    
    # Table Header
    pdf.set_font('Arial', 'B', 10)
    pdf.set_fill_color(200, 220, 255)
    pdf.cell(30, 10, 'Subject', 1, 0, 'C', True)
    pdf.cell(25, 10, 'Theory', 1, 0, 'C', True)
    pdf.cell(25, 10, 'Practical', 1, 0, 'C', True)
    pdf.cell(25, 10, 'Total', 1, 0, 'C', True)
    pdf.cell(15, 10, '%', 1, 0, 'C', True)
    pdf.cell(15, 10, 'Grade', 1, 0, 'C', True)
    pdf.cell(20, 10, 'Status', 1, 1, 'C', True)
    
    # Table Data
    pdf.set_font('Arial', '', 9)
    for row in report_data['subjects_data']:
        pdf.cell(30, 8, row['Subject'], 1, 0, 'L')
        pdf.cell(25, 8, row['Theory'], 1, 0, 'C')
        pdf.cell(25, 8, row['Practical'], 1, 0, 'C')
        pdf.cell(25, 8, row['Total'], 1, 0, 'C')
        pdf.cell(15, 8, str(row['Percentage']), 1, 0, 'C')
        pdf.cell(15, 8, row['Grade'], 1, 0, 'C')
        pdf.cell(20, 8, row['Status'], 1, 1, 'C')
    
    # Summary
    pdf.ln(5)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 8, f"Overall Percentage: {report_data['overall_percentage']}%", 0, 1, 'L')
    pdf.cell(0, 8, f"Overall Status: {report_data['overall_status']}", 0, 1, 'L')
    pdf.cell(0, 8, f"Subjects Passed: {report_data['pass_count']}, Failed: {report_data['fail_count']}", 0, 1, 'L')
    
    # Save PDF to bytes
    import io
    pdf_bytes = pdf.output(dest='S').encode('latin-1')
    return io.BytesIO(pdf_bytes)

def main():
    st.title("CBSE Class XI Report Card Management System")
    
    generator = ReportCardGenerator()
    
    # Input Section
    col1, col2 = st.columns(2)
    with col1:
        student_name = st.text_input("Student Name", "")
    with col2:
        roll_number = st.text_input("Roll Number", "")
    
    stream = st.selectbox("Select Stream", list(generator.subject_configs.keys()))
    custom_stream = st.checkbox("Enter Custom Subjects")
    
    subjects = []
    if not custom_stream:
        subjects = generator.subject_configs[stream]
    else:
        num_custom_subjects = st.number_input("Number of Subjects", min_value=1, max_value=10, value=5)
        subjects = []
        for i in range(num_custom_subjects):
            subject_name = st.text_input(f"Subject {i+1} Name", key=f"custom_subject_{i}")
            if subject_name:
                subjects.append(subject_name)
    
    # Marks entry section
    if student_name and roll_number and subjects:
        st.header("Enter Marks")
        subjects_data = {}
        
        for subject in subjects:
            col1, col2 = st.columns(2)
            
            # Determine max marks for this subject
            max_theory = generator.max_marks_config.get(subject, {"theory_max": 70})["theory_max"]
            max_practical = generator.max_marks_config.get(subject, {"practical_max": 30})["practical_max"]
            
            with col1:
                theory = st.number_input(
                    f"{subject} - Theory (Max: {max_theory})", 
                    min_value=0, 
                    max_value=max_theory, 
                    key=f"{subject}_theory"
                )
            with col2:
                practical = st.number_input(
                    f"{subject} - Practical/Internal (Max: {max_practical})", 
                    min_value=0, 
                    max_value=max_practical, 
                    key=f"{subject}_practical"
                )
            
            subjects_data[subject] = {"theory": theory, "practical": practical}
        
        # Process and display results
        if st.button("Generate Report Card"):
            report_data = generator.generate_report_card_data(
                student_name, roll_number, stream, subjects_data
            )
            
            if report_data:
                st.success("Report Card Generated Successfully!")
                
                # Display results in a table
                df = pd.DataFrame(report_data['subjects_data'])
                st.dataframe(df, use_container_width=True)
                
                # Summary
                st.subheader("Summary")
                st.write(f"**Overall Percentage:** {report_data['overall_percentage']}%")
                st.write(f"**Overall Status:** {report_data['overall_status']}")
                st.write(f"**Subjects Passed:** {report_data['pass_count']}")
                st.write(f"**Subjects Failed:** {report_data['fail_count']}")
                
                # Export options
                col1, col2 = st.columns(2)
                
                with col1:
                    # Generate PDF
                    pdf_bytes = generate_pdf(report_data)
                    st.download_button(
                        label="Download PDF Report Card",
                        data=pdf_bytes,
                        file_name=f"{student_name.replace(' ', '_')}_report_card.pdf",
                        mime="application/pdf"
                    )
                
                with col2:
                    # Generate Excel
                    excel_df = pd.DataFrame(report_data['subjects_data'])
                    excel_df.loc[len(excel_df)] = {
                        "Subject": "SUMMARY",
                        "Theory": f"Total: {report_data['total_obtained']}/{report_data['total_max']}",
                        "Practical": f"%: {report_data['overall_percentage']}%",
                        "Total": f"Status: {report_data['overall_status']}",
                        "Percentage": "",
                        "Grade": "",
                        "Status": ""
                    }
                    
                    excel_buffer = io.BytesIO()
                    with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                        excel_df.to_excel(writer, index=False, sheet_name='Report Card')
                        
                        # Add summary info to another sheet
                        summary_data = {
                            "Parameter": ["Student Name", "Roll Number", "Stream", "Overall Percentage", "Overall Status", "Subjects Passed", "Subjects Failed"],
                            "Value": [
                                report_data['student_name'],
                                report_data['roll_number'],
                                report_data['stream'],
                                f"{report_data['overall_percentage']}%",
                                report_data['overall_status'],
                                report_data['pass_count'],
                                report_data['fail_count']
                            ]
                        }
                        summary_df = pd.DataFrame(summary_data)
                        summary_df.to_excel(writer, index=False, sheet_name='Summary')
                    
                    st.download_button(
                        label="Download Excel Report",
                        data=excel_buffer.getvalue(),
                        file_name=f"{student_name.replace(' ', '_')}_report_card.xlsx",
                        mime="application/vnd.ms-excel"
                    )

if __name__ == "__main__":
    main()