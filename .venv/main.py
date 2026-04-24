
stem_subjects = {
    "English Language": "Enter the English Language marks: ",
    "Kiswahili": "Enter the Kiswahili marks: ",
    "Core Mathematics": "Enter the Core Mathematics marks: ",
    "Physics": "Enter the Physics marks: ",
    "Chemistry": "Enter the Chemistry marks: ",
    "Biology": "Enter the Biology marks: ",
    "Electricity": "Enter the Electricity marks: ",
    "ICT": "Enter the ICT marks: ",


}

social_sciences_subjects = {
    "English Language": "Enter the English Language marks: ",
    "Kiswahili": "Enter the Kiswahili marks: ",
    "Essential Mathematics": "Enter the Essential Mathematics marks: ",
    "History and Citizenship": "Enter the History and Citizenship marks: ",
    "Geography": "Enter the Geography marks: ",
    "Religious Education": "Enter the Religious Education marks: ",
    "Business Studies": "Enter the Business Studies marks: ",
    "Computer Studies": "Enter the Computer Studies marks: ",
}

arts_and_sports_subjects = {
    "English Language": "Enter the English Language marks: ",
    "Kiswahili": "Enter the Kiswahili marks: ",
    "Essential Mathematics": "Enter the Essential Mathematics marks: ",
    "Theater_and_film": "Enter the Theater_and_film marks: ",
    "Music": "Enter the Music marks: ",
    "Biology": "Enter the Biology marks: ",
    "Religious Education": "Enter the Religious Education marks: ",
    "Music": "Enter the Music marks: ",

}

# Ask for track selection
print("\n=== Student Grade Calculator ===")
print("Select your track:")
print("1. STEM (Science, Technology, Engineering, Mathematics)")
print("2. Social Sciences")
print("3. Arts and Sports")

track_choice = input("\nEnter your choice (1/2/3): ").strip()

# Select the appropriate subject list based on track
if track_choice == "1":
    selected_track = "STEM"
    selected_subjects = stem_subjects
elif track_choice == "2":
    selected_track = "Social Sciences"
    selected_subjects = social_sciences_subjects
elif track_choice == "3":
    selected_track = "Arts and Sports"
    selected_subjects = arts_and_sports_subjects
else:
    print("Invalid choice! Please enter 1, 2, or 3.")
    exit()

print(f"\nYou selected: {selected_track}")
print("Enter the marks for each subject:")

# Collect marks for selected track
marks = {}
for subject, prompt in selected_subjects.items():
    while True:
        try:
            mark = int(input(prompt))
            if 0 <= mark <= 100:
                marks[subject] = mark
                break
            else:
                print("Please enter marks between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

# Calculate total and average
Total = sum(marks.values())
num_subjects = len(marks)
Average = Total / num_subjects

print("\n=== Results ===")
print(f"Track: {selected_track}")
print(f"Total marks: {Total}")
print(f"Average marks: {Average:.2f}")

# Determine grade
if Average >= 90:
    print("Grade: EE1")
elif Average >= 76:
    print("Grade: EE2")
elif Average >= 61:
    print("Grade: ME1")
elif Average >= 54:
    print("Grade: ME2")  
elif Average >= 40:
    print("Grade: AE1") 
elif Average >= 30:
    print("Grade: AE2") 
elif Average >= 20:
    print("Grade: BE1") 
else:
    print("Grade: BE2")