#!/usr/bin/env python3
"""
Student Grade Calculator
Input student names and their scores for multiple subjects, calculate averages,
assign letter grades, find class topper, and export a report as a .txt or .csv file.
"""

import csv
import json
from datetime import datetime
from typing import Dict, List, Tuple, Optional

class Student:
    def __init__(self, name: str, subjects: Dict[str, float]):
        self.name = name
        self.subjects = subjects
        self.average = self.calculate_average()
        self.grade = self.assign_letter_grade()
        self.rank = 0
    
    def calculate_average(self) -> float:
        """Calculate average score across all subjects."""
        if not self.subjects:
            return 0.0
        return sum(self.subjects.values()) / len(self.subjects)
    
    def assign_letter_grade(self) -> str:
        """Assign letter grade based on average score."""
        avg = self.average
        if avg >= 90:
            return 'A+'
        elif avg >= 85:
            return 'A'
        elif avg >= 80:
            return 'A-'
        elif avg >= 75:
            return 'B+'
        elif avg >= 70:
            return 'B'
        elif avg >= 65:
            return 'B-'
        elif avg >= 60:
            return 'C+'
        elif avg >= 55:
            return 'C'
        elif avg >= 50:
            return 'C-'
        elif avg >= 45:
            return 'D'
        else:
            return 'F'
    
    def get_grade_point(self) -> float:
        """Get grade point for GPA calculation."""
        grade_points = {
            'A+': 4.0, 'A': 4.0, 'A-': 3.7,
            'B+': 3.3, 'B': 3.0, 'B-': 2.7,
            'C+': 2.3, 'C': 2.0, 'C-': 1.7,
            'D': 1.0, 'F': 0.0
        }
        return grade_points.get(self.grade, 0.0)
    
    def to_dict(self) -> Dict:
        """Convert student to dictionary for export."""
        return {
            'name': self.name,
            'subjects': self.subjects,
            'average': round(self.average, 2),
            'grade': self.grade,
            'grade_point': self.get_grade_point(),
            'rank': self.rank
        }

class GradeCalculator:
    def __init__(self):
        self.students: List[Student] = []
        self.subjects: List[str] = []
        self.class_average = 0.0
        self.class_stats = {}
    
    def add_student(self, name: str, subjects: Dict[str, float]) -> None:
        """Add a new student to the class."""
        student = Student(name, subjects)
        self.students.append(student)
        
        # Update subjects list if needed
        for subject in subjects.keys():
            if subject not in self.subjects:
                self.subjects.append(subject)
        
        self.update_rankings()
        self.calculate_class_stats()
    
    def update_rankings(self) -> None:
        """Update student rankings based on average scores."""
        # Sort students by average (descending)
        sorted_students = sorted(self.students, key=lambda s: s.average, reverse=True)
        
        # Assign ranks
        for i, student in enumerate(sorted_students, 1):
            student.rank = i
    
    def calculate_class_stats(self) -> None:
        """Calculate class statistics."""
        if not self.students:
            return
        
        # Class average
        total_average = sum(student.average for student in self.students)
        self.class_average = total_average / len(self.students)
        
        # Subject-wise statistics
        subject_stats = {}
        for subject in self.subjects:
            scores = [student.subjects.get(subject, 0) for student in students if subject in student.subjects]
            if scores:
                subject_stats[subject] = {
                    'average': sum(scores) / len(scores),
                    'highest': max(scores),
                    'lowest': min(scores),
                    'count': len(scores)
                }
        
        self.class_stats = subject_stats
    
    def get_class_topper(self) -> Optional[Student]:
        """Get the top-performing student."""
        if not self.students:
            return None
        return max(self.students, key=lambda s: s.average)
    
    def get_subject_topper(self, subject: str) -> Optional[Student]:
        """Get the top-performing student for a specific subject."""
        students_with_subject = [s for s in self.students if subject in s.subjects]
        if not students_with_subject:
            return None
        return max(students_with_subject, key=lambda s: s.subjects[subject])
    
    def get_failed_students(self) -> List[Student]:
        """Get students who failed (grade F)."""
        return [s for s in self.students if s.grade == 'F']
    
    def get_honor_students(self) -> List[Student]:
        """Get honor roll students (A grades)."""
        return [s for s in self.students if s.grade.startswith('A')]
    
    def input_student_data(self) -> None:
        """Input student data interactively."""
        print("\n" + "=" * 60)
        print("STUDENT GRADE CALCULATOR")
        print("=" * 60)
        
        # Get subjects
        print("\nEnter subjects (one per line, empty line to finish):")
        while True:
            subject = input(f"Subject {len(self.subjects) + 1}: ").strip()
            if not subject:
                break
            self.subjects.append(subject)
        
        if not self.subjects:
            print("No subjects entered. Using default subjects.")
            self.subjects = ["Math", "Science", "English", "History", "Geography"]
        
        print(f"\nSubjects: {', '.join(self.subjects)}")
        
        # Input students
        while True:
            print(f"\n{'-'*40}")
            name = input("Student name (or 'done' to finish): ").strip()
            
            if name.lower() == 'done':
                break
            
            if not name:
                print("Name cannot be empty!")
                continue
            
            # Check for duplicate
            if any(s.name.lower() == name.lower() for s in self.students):
                print("Student with this name already exists!")
                continue
            
            # Input scores
            subjects_scores = {}
            print(f"\nEnter scores for {name}:")
            
            for subject in self.subjects:
                while True:
                    try:
                        score_input = input(f"{subject} (0-100): ").strip()
                        if not score_input:
                            score = 0
                        else:
                            score = float(score_input)
                        
                        if 0 <= score <= 100:
                            subjects_scores[subject] = score
                            break
                        else:
                            print("Score must be between 0 and 100!")
                    except ValueError:
                        print("Please enter a valid number!")
            
            self.add_student(name, subjects_scores)
            print(f"Added student: {name} (Average: {subjects_scores and sum(subjects_scores.values())/len(subjects_scores):.2f})")
    
    def display_results(self) -> None:
        """Display all results."""
        if not self.students:
            print("No student data available!")
            return
        
        print("\n" + "=" * 80)
        print("CLASS RESULTS")
        print("=" * 80)
        
        # Class statistics
        print(f"\nClass Statistics:")
        print(f"Total Students: {len(self.students)}")
        print(f"Class Average: {self.class_average:.2f}")
        print(f"Honor Roll Students: {len(self.get_honor_students())}")
        print(f"Failed Students: {len(self.get_failed_students())}")
        
        # Class topper
        topper = self.get_class_topper()
        if topper:
            print(f"Class Topper: {topper.name} ({topper.average:.2f})")
        
        print("\n" + "-" * 80)
        print("INDIVIDUAL RESULTS")
        print("-" * 80)
        
        # Header
        header = f"{'Rank':<5} {'Name':<20} {'Average':<10} {'Grade':<6} {'GPA':<6}"
        print(header)
        print("-" * len(header))
        
        # Student results
        for student in sorted(self.students, key=lambda s: s.rank):
            print(f"{student.rank:<5} {student.name:<20} {student.average:<10.2f} "
                  f"{student.grade:<6} {student.get_grade_point():<6.2f}")
        
        # Subject-wise statistics
        if self.class_stats:
            print("\n" + "-" * 80)
            print("SUBJECT-WISE STATISTICS")
            print("-" * 80)
            
            for subject, stats in self.class_stats.items():
                topper = self.get_subject_topper(subject)
                topper_name = topper.name if topper else "N/A"
                
                print(f"\n{subject}:")
                print(f"  Average: {stats['average']:.2f}")
                print(f"  Highest: {stats['highest']:.2f} ({topper_name})")
                print(f"  Lowest: {stats['lowest']:.2f}")
                print(f"  Students: {stats['count']}")
    
    def export_to_txt(self, filename: str = None) -> None:
        """Export results to text file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"grade_report_{timestamp}.txt"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write("=" * 80 + "\n")
                f.write("STUDENT GRADE REPORT\n")
                f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                f.write("=" * 80 + "\n\n")
                
                # Class statistics
                f.write("CLASS STATISTICS\n")
                f.write("-" * 40 + "\n")
                f.write(f"Total Students: {len(self.students)}\n")
                f.write(f"Class Average: {self.class_average:.2f}\n")
                f.write(f"Honor Roll Students: {len(self.get_honor_students())}\n")
                f.write(f"Failed Students: {len(self.get_failed_students())}\n")
                
                topper = self.get_class_topper()
                if topper:
                    f.write(f"Class Topper: {topper.name} ({topper.average:.2f})\n")
                
                f.write("\n")
                
                # Individual results
                f.write("INDIVIDUAL RESULTS\n")
                f.write("-" * 40 + "\n")
                
                header = f"{'Rank':<5} {'Name':<20} {'Average':<10} {'Grade':<6} {'GPA':<6}\n"
                f.write(header)
                f.write("-" * len(header) + "\n")
                
                for student in sorted(self.students, key=lambda s: s.rank):
                    f.write(f"{student.rank:<5} {student.name:<20} {student.average:<10.2f} "
                           f"{student.grade:<6} {student.get_grade_point():<6.2f}\n")
                
                # Subject-wise statistics
                if self.class_stats:
                    f.write("\nSUBJECT-WISE STATISTICS\n")
                    f.write("-" * 40 + "\n")
                    
                    for subject, stats in self.class_stats.items():
                        topper = self.get_subject_topper(subject)
                        topper_name = topper.name if topper else "N/A"
                        
                        f.write(f"\n{subject}:\n")
                        f.write(f"  Average: {stats['average']:.2f}\n")
                        f.write(f"  Highest: {stats['highest']:.2f} ({topper_name})\n")
                        f.write(f"  Lowest: {stats['lowest']:.2f}\n")
                        f.write(f"  Students: {stats['count']}\n")
                
                # Detailed student scores
                f.write("\nDETAILED SCORES\n")
                f.write("-" * 40 + "\n")
                
                for student in sorted(self.students, key=lambda s: s.rank):
                    f.write(f"\n{student.name} (Rank: {student.rank})\n")
                    for subject in self.subjects:
                        score = student.subjects.get(subject, 'N/A')
                        f.write(f"  {subject}: {score}\n")
                    f.write(f"  Average: {student.average:.2f} ({student.grade})\n")
            
            print(f"Report exported to: {filename}")
            
        except Exception as e:
            print(f"Error exporting to text file: {e}")
    
    def export_to_csv(self, filename: str = None) -> None:
        """Export results to CSV file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"grade_report_{timestamp}.csv"
        
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                
                # Header
                header = ['Rank', 'Name'] + self.subjects + ['Average', 'Grade', 'GPA']
                writer.writerow(header)
                
                # Data rows
                for student in sorted(self.students, key=lambda s: s.rank):
                    row = [
                        student.rank,
                        student.name
                    ]
                    
                    # Subject scores
                    for subject in self.subjects:
                        row.append(student.subjects.get(subject, ''))
                    
                    # Summary
                    row.extend([
                        round(student.average, 2),
                        student.grade,
                        round(student.get_grade_point(), 2)
                    ])
                    
                    writer.writerow(row)
            
            print(f"Data exported to: {filename}")
            
        except Exception as e:
            print(f"Error exporting to CSV file: {e}")
    
    def export_to_json(self, filename: str = None) -> None:
        """Export results to JSON file."""
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"grade_report_{timestamp}.json"
        
        try:
            data = {
                'generated': datetime.now().isoformat(),
                'class_stats': {
                    'total_students': len(self.students),
                    'class_average': round(self.class_average, 2),
                    'honor_roll_count': len(self.get_honor_students()),
                    'failed_count': len(self.get_failed_students()),
                    'class_topper': self.get_class_topper().name if self.get_class_topper() else None
                },
                'subjects': self.subjects,
                'subject_stats': self.class_stats,
                'students': [student.to_dict() for student in sorted(self.students, key=lambda s: s.rank)]
            }
            
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            print(f"Data exported to: {filename}")
            
        except Exception as e:
            print(f"Error exporting to JSON file: {e}")

def main():
    """Main function."""
    calculator = GradeCalculator()
    
    # Input student data
    calculator.input_student_data()
    
    if not calculator.students:
        print("No student data entered. Exiting.")
        return
    
    # Display results
    calculator.display_results()
    
    # Export options
    while True:
        print("\n" + "=" * 40)
        print("EXPORT OPTIONS")
        print("=" * 40)
        print("1. Export as Text (.txt)")
        print("2. Export as CSV (.csv)")
        print("3. Export as JSON (.json)")
        print("4. Export all formats")
        print("5. Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == '1':
            calculator.export_to_txt()
        elif choice == '2':
            calculator.export_to_csv()
        elif choice == '3':
            calculator.export_to_json()
        elif choice == '4':
            calculator.export_to_txt()
            calculator.export_to_csv()
            calculator.export_to_json()
        elif choice == '5':
            break
        else:
            print("Invalid choice! Please try again.")
    
    print("Grade Calculator completed!")

if __name__ == "__main__":
    main()
