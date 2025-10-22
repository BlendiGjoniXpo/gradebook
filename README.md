GRADEBOOK STUDENT MANAGEMENT XPONIAN
--
---
SETUP INSTRUCTIONS:
+ To create and activate virtual environment: run these
  + python -m venv venv
  + venv\Scripts\activate     # (on Windows)
  + source venv/bin/activate  # (on macOS/Linux)
---
+ First, user needs to navigate to project's root directory, and run "python seed.py" on terminal, to seed sample data.
+ Second to run the program, user can run different commands, for different features:
  + [python main.py add-student --name "Filan"], to add a new student with specified name.

  + [python main.py add_course --code "XPO123" --title "Xponians 123], to add a new course with code and title.
  
  + [python main.py enroll --student_id 1 --course "XPO123"], to enroll an existing student to a specific course.
  
  + [python main.py add-grade --student_id 1 --course "XPO123" --grade 95], to add a grade for a student in a specific course.
  
  + [python main.py list students], to list all students in the system.
  
  + [python main.py list courses], to list all available courses.
  
  + [python main.py list enrollments], to list all active enrollments.
  
  + [python main.py avg --student_id 1 --course "XPO123"], to calculate the average grade of a student for a given course.
  
  + [python main.py gpa --student_id 1], to calculate the GPA for a student based on all enrolled courses.

+ To run tests, on root directory, run the command "python -m unittest test.test" interminal.


PROJECT STRUCTURE
--

gradebook/ \
│\
├── gradebook/\
│ ├── service.py\
│ ├── storage.py\
│ └── init.py\
│\
├── scripts/\
│ └── seed.py\
│\
├── tests/\
│ └── test_service.py\
│\
├── data/\
│ └── gradebook.json\
│\
├── logs/\
│ └── app.log\
│\
├── main.py\
└── README.md\