# Problem Statement: Healthcare Patient Risk Assessment System
# Objective
# A hospital wants to automate its patient screening process by developing a Healthcare Patient Risk Assessment System using Python if-elif-else statements.
# When a patient visits the hospital, basic health information is collected during the initial check-up. Based on the patient's vital signs, the system should determine the patient's health risk level and display the appropriate recommendation.
# The objective of this assignment is to implement the complete business logic using only if-elif-else statements.

# Business Scenario
# Every patient undergoes a preliminary health examination where the following information is recorded:
# Patient Name 
# Patient Age 
# Body Temperature (°C) 
# Heart Rate (BPM) 
# Oxygen Saturation (SpO₂) 
# Based on these values, the hospital wants to classify the patient into different health risk categories.

# Business Rules
# Rule 1 – Critical Condition
# If:
# Oxygen Level is less than 90 
# OR
# Temperature is greater than 40°C 
# Display:
# Risk Level: Critical 
# Recommendation: Immediately transfer the patient to ICU. 

# Rule 2 – High Risk
# If:
# Oxygen Level is between 90 and 94 
# OR
# Temperature is between 38°C and 40°C 
# Display:
# Risk Level: High 
# Recommendation: Doctor consultation and hospital admission required. 

# Rule 3 – Medium Risk
# If:
# Heart Rate is greater than 100 BPM 
# OR
# Age is greater than 60 years 
# Display:
# Risk Level: Medium 
# Recommendation: Keep the patient under observation. 

# Rule 4 – Low Risk
# Otherwise
# Display:
# Risk Level: Low 
# Recommendation: Patient is healthy and can go home after consultation. 

# Input
# The application should accept the following inputs from the user:
# Patient Name 
# Age 
# Temperature 
# Heart Rate 
# Oxygen Level 

# Expected Output
# The system should display:
# Patient Name 
# Risk Level 
# Recommendation 

# Constraints
# Learners must use:
# Python if 
# Python elif 
# Python else 
# Change Request
# The hospital management introduces a new requirement.
# If the patient's age is 75 years or above, the system should additionally display:
# Senior Citizen 
# Priority Consultation Required 
# The existing functionality should continue to work without affecting the previous business rules.

# Assignment Tasks
# Task 1
# Develop the complete application in Python by implementing all the business rules using if-elif-else statements.

# Task 2
# Create a new repository on GitHub and upload your project.

# Task 3
# Commit your initial implementation with a meaningful commit message.

# Task 4
# Implement the new Senior Citizen Priority requirement as part of the change request.

# Task 5
# Commit the updated code with an appropriate commit message and push the latest changes to GitHub.

# Task 6
# On a different machine (or a different local workspace), clone the repository.
# Verify that the project is available locally and execute the application successfully.

# Task 7
# Make one additional enhancement of your choice (for example, improve the output formatting or add one more business validation), commit the changes, and synchronize them with the remote repository.

# Learning Outcomes
# After completing this assignment, learners should be able to:
# Apply real-world healthcare business logic using Python if-elif-else. 
# Translate business requirements into program logic. 
# Work with version control using Git and GitHub. 
# Manage multiple commits as requirements evolve. 
# Clone and work with the same project on another machine.

# Problem Statement: Healthcare Patient Risk Assessment System

# Problem Statement: Healthcare Patient Risk Assessment System

name=input("Enter the patient name : ")
age=int(input("Enter the patient age : "))
temperature=float(input("Enter the body temperature (°C) : "))
heart_rate=int(input("Enter the heart rate (BPM) : "))
oxygen=int(input("Enter the oxygen saturation (SpO₂) : "))

if age<0 :
    print("Invalid age entered.")

elif temperature<30 or temperature>45 :
    print("Invalid body temperature entered.")

elif heart_rate<=0 :
    print("Invalid heart rate entered.")

elif oxygen<0 or oxygen>100 :
    print("Invalid oxygen level entered.")

else :

    if oxygen<90 or temperature>40 :
        risk="Critical"
        recommendation="Immediately transfer the patient to ICU."

    elif (oxygen>=90 and oxygen<=94) or (temperature>=38 and temperature<=40) :
        risk="High"
        recommendation="Doctor consultation and hospital admission required."

    elif heart_rate>100 or age>60 :
        risk="Medium"
        recommendation="Keep the patient under observation."

    else :
        risk="Low"
        recommendation="Patient is healthy and can go home after consultation."

    print(f"Patient Name : {name}")
    print(f"Patient Age : {age}")
    print(f"Body Temperature : {temperature} °C")
    print(f"Heart Rate : {heart_rate} BPM")
    print(f"Oxygen Saturation : {oxygen}%")
    print(f"Risk Level : {risk}")
    print(f"Recommendation : {recommendation}")

    if age>=75 :
        print("Senior Citizen")
        print("Priority Consultation Required")