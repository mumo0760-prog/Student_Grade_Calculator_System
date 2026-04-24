#print("Enter the marks for each subject:")
English_language_marks = int(input("Enter the English Language marks: "))
Core_math_marks = int(input("Enter the Core Math marks: "))
Essential_math_marks = int(input("Enter the Essential Math marks: "))
Science_marks = int(input("Enter the Science marks: "))
kiswahili_marks = int(input("Enter the Swahili marks: "))
social_marks = int(input("Enter the Social Studies marks: "))
history_and_citizenship_marks = int(input("Enter the History and Citizenship marks: "))
religious_education_marks = int(input("Enter the Religious Education marks: "))
ICT_marks = int(input("Enter the ICT marks: "))
CSL_marks = int(input("Enter the CSL marks: "))
Music_marks = int(input("Enter the Music marks: "))
french_marks = int(input("Enter the French marks: "))
German_marks = int(input("Enter the German marks: "))
Agriculture_marks = int(input("Enter the Agriculture marks: "))
Business_studies_marks = int(input("Enter the Business Studies marks: "))
home_science_marks = int(input("Enter the Home Science marks: "))
metal_work_marks = int(input("Enter the Metal Work marks: "))
marine_and_fishery_marks = int(input("Enter the Marine and Fishery marks: "))
Aviation_technology_marks = int(input("Enter the Aviation Technology marks: "))
English_literature_marks = int(input("Enter the English Literature marks: "))
chemistry_marks = int(input("Enter the Chemistry marks: "))
physics_marks = int(input("Enter the Physics marks: "))
Biology_marks = int(input("Enter the Biology marks: "))
Theatre_and_film_marks = int(input("Enter the Theatre and Film marks: "))
Building_and_construction_marks = int(input("Enter the Building and Construction marks: "))
Electricity_marks = int(input("Enter the Electricity marks: "))
Geography_marks = int(input("Enter the Geography marks: "))
Total = English_language_marks + Core_math_marks + Essential_math_marks + Science_marks + kiswahili_marks + social_marks + history_and_citizenship_marks + religious_education_marks + ICT_marks + CSL_marks + Music_marks + french_marks + German_marks + Agriculture_marks + Business_studies_marks + home_science_marks + metal_work_marks + marine_and_fishery_marks + Aviation_technology_marks + English_literature_marks + chemistry_marks + physics_marks + Biology_Marks + Theatre_and_film_Marks + Building_and_construction_Marks + Electricity_Marks + Geography_Marks
#Total = English_language_marks + Core_math_marks + Essential_math_marks + Science_marks + kiswahili_marks
Average = Total / 25
print("Total marks: ", Total)

print("Average marks: ", Average)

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

else:print("Grade: BE2")