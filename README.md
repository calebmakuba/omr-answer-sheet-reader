OMR Answer Sheet Reader

Printed Examination Answer Sheet Marker

Project Overview

The OMR (Optical Mark Recognition) Answer Sheet Reader is a computer vision-based project designed to automatically read and process marked answers on printed examination answer sheets.

The system uses image processing techniques to identify marked answer areas, recognize selected answers, and calculate examination scores.

##Project Objectives

* Develop a system for reading printed examination answer sheets.
* Apply image processing techniques to detect marked answers.
* Use OpenCV for image processing and analysis.
* Improve the accuracy and efficiency of examination marking.
* Reduce manual effort involved in grading objective examinations.

Technologies Used

* Python
* OpenCV
* NumPy
* Matplotlib
* Visual Studio Code
* Git and GitHub

Project Structure

omr-answer-sheet-reader/
│
├── docs/
├── src/
│   └── env_test.py
├── dataset/
├── results/
├── test.jpg
└── README.md

Installation

Ensure that Python is installed on your computer.

##Install the required libraries:

pip install opencv-python numpy matplotlib

Running the Environment Test

Navigate to the source directory:

cd src

Run the environment test:

python env_test.py

Project Status

Currently under development.

The initial project structure and development environment have been established. Implementation of the actual OMR detection and answer recognition functionality is ongoing.

Future Improvements

* Answer sheet image preprocessing.
* Automatic bubble detection.
* Answer recognition.
* Automatic score calculation.
* Export examination results.
* Improved detection accuracy and reliability.

Project Goal

The ultimate goal is to develop an automated examination marking system that can read printed multiple-choice answer sheets, identify students’ responses, and calculate their scores efficiently.

Printed Answer Sheet Marker Reader Using Computer Vision (OMR)

1. Project Overview

This project aims to develop an automated examination answer-sheet reader using Python and OpenCV.

The system will use Optical Mark Recognition (OMR) and computer vision techniques to identify marked answers on printed multiple-choice answer sheets, compare them with an answer key, and calculate students’ scores.

The goal is to reduce the time and effort required to mark objective examination papers manually.

2. Project Team

Name	s
1. Caleb Maajeg-Makuba
2. Kenneth Bear	
3. Emmanuelyeboah Asare	
4. Percy Norman	
5. Llegubo Kofi Owusu


3. Individual Responsibilities

Caleb Maajeg-Makuba — Team Leader

* Coordinate and supervise the project.
* Assign and monitor weekly tasks.
* Manage the GitHub repository and collaborator access.
* Contribute to the technical development of the system.
* Review and integrate members’ work.
* Monitor deadlines and update project progress.
* Ensure evidence of completed work is uploaded to GitHub.

Kenneth Bear

* Lead the initial image preprocessing activities.
* Work on image loading, resizing, grayscale conversion, blurring and thresholding.
* Assist with testing preprocessing techniques.
* Guide and work with Emmanuelyeboah on related tasks.

Llegubo Kofi Owusu

* Lead research and practical work on edge detection and contour detection.
* Explore techniques for identifying answer-sheet boundaries.
* Test edge detection and contour detection.
* Guide and work with Percy on related tasks.

Emmanuelyeboah Asare

* Work with Kenneth on image preprocessing.
* Learn and practise the use of OpenCV.
* Assist with testing different image-processing techniques.
* Record observations and help organise test images.

Percy Norman

* Work with Kofi on edge detection and contour detection.
* Learn and practise relevant OpenCV techniques.
* Assist with testing and recording results.
* Help organise project evidence and documentation.

Note: These are initial responsibilities. Tasks may be adjusted as the project develops, and every member is expected to participate in learning, testing and development

Week	Planned Activities	Status
1	Discuss project topic, install Python and required libraries, create GitHub repository and perform initial OpenCV test.	 completed
2	Define project requirements, agree on answer-sheet design and begin image preprocessing.	Pending
3	Collect and organise sample answer-sheet images and develop preprocessing further.	Pending
4	Develop answer-sheet boundary detection and perspective correction.	Pending
5	Work on detecting answer bubbles and mapping their positions.	Pending
6	Develop techniques for recognising filled, blank and multiple-marked bubbles.	Pending
7	Compare detected answers with an answer key and calculate scores.	Pending
8	Work on student identification and processing multiple answer sheets.	Pending
9	Develop the system’s user interface.	Pending
10	Integrate the different system components.	Pending
11	Test the system, identify errors and make corrections.	Pending
12	Complete documentation, prepare the demonstration and final presentation.	Pending

5. Actual Project Progress

Work Completed So Far

* The team discussed and agreed on the project topic.
* Python was installed for project development.
* OpenCV and other required Python libraries were installed for initial testing.
* A GitHub repository was created by the team leader.
* The initial project folder structure was created.
* A basic OpenCV test was performed using a sample image.
* The original and grayscale image outputs were captured as evidence.
* Screenshots were uploaded into the repository’s docs folder.
* A requirements.txt file was created to list the project’s Python dependencies.
* The team leader began organising collaborator access so members can contribute to the repository.

Important: The initial image test was performed using a sample picture. It was used to verify the OpenCV environment and basic image processing. It was not an actual examination answer-sheet recognition test.

6. Repository Structure

The repository is organised as follows:

omr-answer-sheet-reader/
│
├── dataset/
│   └── test.jpg
│
├── docs/
│   ├── original_image.png
│   └── grayscale_image.png
│
├── results/
│
├── src/
│   └── env_test.py
│
├── README.md
└── requirements.txt

The structure will be expanded as development continues.

7. Project Monitoring and Accountability

GitHub will serve as the team’s central project workspace.

Each member is expected to:

* Complete assigned tasks.
* Upload relevant source code and project files.
* Commit their changes using their own GitHub account.
* Provide evidence of completed work where appropriate.
* Communicate difficulties or delays to the team leader.

The team leader will:

* Monitor contributions and progress.
* Review submitted work.
* Ensure completed tasks are properly integrated.
* Update the weekly progress records.
* Report completed and outstanding activities honestly.

8. Project Repository

GitHub Repository:

https://github.com/calebmakuba/omr-answer-sheet-reader

9. Project Status

Current Stage: Initial Project Foundation and Environment Setup.

The team has started the project by discussing the topic, setting up the development environment, creating the GitHub repository and performing a basic OpenCV test.

The actual OMR recognition and marking functionality is yet to be developed.

This README will be updated as the project progresses through the twelve-week schedule.