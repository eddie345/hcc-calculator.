# --- STEP 1: The Logic ---
def get_class_honors(value, mode):
    if mode == "GPA" :
        if value >= 3.60 : return "First Class"
        if value >= 3.0 : return "Second Class Upper"
        if value >= 2.0: return "Second Class Lower"
        if value >= 1.0 : return "Third Class"
        else:
            return "Fail"
    
    elif mode == "CWA":
        
        if value >= 70 : return "First Class"
        if value >= 60 : return "Second Class Upper "
        if value >= 50 : return "Second Class Lower "
        if value >= 40 : return "Third Class "
        else:
            return "Fail"


# --- STEP 2: THE INTERACTION ---
print("1: CWA to GPA | 2: GPA to CWA")
option = input("Enter option (1 or 2): ")
    
# --- STEP 3: THE EXECUTION ---
if option == "1":
    # Variable 'cwa' is born here
    cwa = float(input("Enter your CWA: "))
    # Variable 'gpa' is born here
    gpa = round((cwa * 4) / 100, 2)
    
    # We call the function and 'catch' the result in 'honor'
    honor = get_class_honors(gpa, "GPA")
    
    print(f"\n--- UCC RESULT ---")
    print(f"GPA: {gpa}")
    print(f"Classification: {honor}")

elif option == "2":
    # Variable 'gpa' is born here
    gpa = float(input("Enter your GPA: "))
    # Variable 'cwa' is born here
    cwa = round((gpa * 100) / 4, 2)
    
    # We call the function and 'catch' the result in 'honor'
    honor = get_class_honors(cwa, "CWA")
    
    print(f"\n--- UCC RESULT ---")
    print(f"CWA: {cwa}")
    print(f"Classification: {honor}")

else:
    print("Invalid option. Please run the program again.")
        

