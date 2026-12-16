OMR Answer Sheet Reader
Printed Examination Answer Sheet Marker


1. Project Overview
The OMR (Optical Mark Recognition) Answer Sheet Reader is a computer vision-based project designed to automatically read and process marked answers on printed examination answer sheets.
The system uses image processing techniques to identify marked answer areas, recognize selected answers, and calculate examination scores.

2. Project Objectives
    • Develop a system for reading printed examination answer sheets.
    • Apply image processing techniques to detect marked answers.
    • Use OpenCV for image processing and analysis.
    • Improve the accuracy and efficiency of examination marking.
    • Reduce manual effort involved in grading objective examinations.

3. Technologies Used
The project uses the following technologies:
    • Python – Main programming language.
    • OpenCV – Image processing and computer vision.
    • NumPy – Numerical operations and array processing.
    • Matplotlib – Image visualization.
    • Visual Studio Code – Development environment.
    • Git and GitHub – Version control and project management.

4. Project Structure
omr-answer-sheet-reader/
│
├── docs/
├── src/
│   └── env_test.py
├── dataset/
├── results/
├── test.jpg
└── README.md

5. Installation
First, ensure that Python is installed on your computer.
Install the required Python libraries using:
pip install opencv-python numpy matplotlib
6. Running the Environment Test
Navigate to the source directory:
cd src
Run the environment test:
python env_test.py

7. Project Status
Currently under development.
The initial project structure and development environment have been established. Implementation of the actual OMR detection and answer recognition functionality is ongoing.

8. Future Improvements
The following features are planned for future development:
   • Answer sheet image preprocessing.
   • Automatic answer bubble detection.
   • Recognition of selected answers.
   • Automatic examination score calculation.
   • Exporting examination results.
   • Improved detection accuracy and reliability.

9. Project Goal
The ultimate goal is to develop an automated examination marking system that can read printed multiple-choice answer sheets, identify students’ responses, and calculate their scores efficiently.
