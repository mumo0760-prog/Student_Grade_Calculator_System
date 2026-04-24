# Student Grade Calculator System

A Python-based command-line application that calculates student grades based on their chosen academic track and the marks they obtained in various subjects.

## Features

 **Track-Based Subject Selection**
- Choose from three academic tracks:
  - **STEM** (Science, Technology, Engineering, Mathematics)
  - **Social Sciences**
  - **Arts and Sports**

 **Automatic Grade Calculation**
- Calculates total marks and average marks
- Assigns grades based on average performance
- Only includes relevant subjects for the selected track

**Input Validation**
- Validates mark entries (0-100 range)
- Ensures only valid numerical input
- User-friendly error messages

## Tracks and Subjects

### STEM Track
- English Language
- Kiswahili
- Core Mathematics
- Physics
- Chemistry
- Biology
- Electricity
- ICT

### Social Sciences Track
- English Language
- Kiswahili
- Essential Mathematics
- History and Citizenship
- Geography
- Religious Education
- Business Studies
- Computer Studies

### Arts and Sports Track
- English Language
- Kiswahili
- Essential Mathematics
- Theater and Film
- Music
- Biology
- Religious Education

## Grading Scale

| Average Marks | Grade |
|---------------|-------|
| 90 and above  | EE1   |
| 76 - 89       | EE2   |
| 61 - 75       | ME1   |
| 54 - 60       | ME2   |
| 40 - 53       | AE1   |
| 30 - 39       | AE2   |
| 20 - 29       | BE1   |
| Below 20      | BE2   |

## Requirements

- Python 3.x

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd Student_Grade_Calculator_System
```

2. Create and activate a virtual environment (optional but recommended):
```bash
python -m venv .venv
```

**On Windows:**
```bash
.venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source .venv/bin/activate
```

## Usage

1. Run the application:
```bash
python main.py
```

2. Select your academic track when prompted:
```
=== Student Grade Calculator ===
Select your track:
1. STEM (Science, Technology, Engineering, Mathematics)
2. Social Sciences
3. Arts and Sports

Enter your choice (1/2/3): 
```

3. Enter your marks for each subject (0-100):
```
You selected: STEM
Enter the marks for each subject:
Enter the English Language marks: 85
Enter the Kiswahili marks: 78
...
```

4. View your results:
```
=== Results ===
Track: STEM
Total marks: 650
Average marks: 81.25
Grade: EE2
```

## Example Usage

```bash
$ python main.py

=== Student Grade Calculator ===
Select your track:
1. STEM (Science, Technology, Engineering, Mathematics)
2. Social Sciences
3. Arts and Sports

Enter your choice (1/2/3): 1

You selected: STEM
Enter the marks for each subject:
Enter the English Language marks: 92
Enter the Kiswahili marks: 88
Enter the Core Mathematics marks: 95
Enter the Physics marks: 90
Enter the Chemistry marks: 87
Enter the Biology marks: 89
Enter the Electricity marks: 91
Enter the ICT marks: 93

=== Results ===
Track: STEM
Total marks: 725
Average marks: 90.63
Grade: EE1
```

## Project Structure

```
Student_Grade_Calculator_System/
├── .venv/                  # Virtual environment folder
│   └── main.py             # Main application file
├── .git/                   # Git repository
└── README.md               # This file
```

## Error Handling

The application includes robust error handling for:
- Invalid track selection
- Non-numeric input for marks
- Marks outside the 0-100 range

## Future Enhancements

- Add student name and ID tracking
- Store results to a file or database
- Generate detailed performance reports
- Add support for weighted subjects
- Create a graphical user interface (GUI)

## Author

Student Grade Calculator System

## License

This project is open source and available for educational purposes.

## Support

For issues or suggestions, please reach out or create an issue in the repository.
