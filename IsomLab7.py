#Anthony Isom, Lab 7, improving upon the issue of transcripts from lab 6 but using imported and exporting files

#Print statement to show the user what the program is doing, and how they should prepare their files for the code to function properly.
print("This program will process a student's course history—represented as a tuple of raw, unformatted text strings—and sorts their completed courses into designated General Education (Gen Ed) category bins. It will also calculate the total credits for each category.\n\nPlease ensure that the input file is formatted correctly by downloading and implementing the student transcript and gen ed categories as a tsv file. Additionally make sure name of file has no whitespace.\n\nThe output will be saved to a specified file listed from an inputted student ID .")


def read_gen_ed_mapping(filename):
    '''read_gen_ed_mapping takes the imported Ged ED catalog and reads the data stored. Specifically, this function will create a dictionary with the key being the categories and the values being course code, and save information as a new file.
    
    Parameter: 
    filename(string): The name of the of the configuration file(which is the Gen ED Mapping file)

    Returns:
    A dictionary (gen ed dict) with the keys being the categories and the values are a list of course codes (of completed courses) '''
    gen_ed_mapping = {}
    with open(filename, 'r') as file: #want to read file and store the information in a dictionary with the key being the categories and the values being course code.
        lines = file.readlines()
        for line in lines[1:]: #skip the first line since it is the header and not needed for the dictionary, then goign through necessary columns
            #print(line)
            line_list = line.split("\t")
            part1_cc = line_list[0].strip()
            part2_cc = line_list[1].strip()
            category = line_list[3].strip()
            course_code = part1_cc + "-" + part2_cc
            
            #adding the course to the right category in the dictionary.
            if category not in gen_ed_mapping:
                gen_ed_mapping[category] = []
            
            gen_ed_mapping[category].append(course_code)
    return gen_ed_mapping

def read_student_transcript(filename):
    ''' read_student_transcript takes in an imputed transcript file and reads the data. It takes this data and returns a list of courses a student has taken in order to be inputted in the code from lab 6.
    
    Parameter: 
    filename(string): The name of the student's transcript file (different from previous function)
	
    Return: 
    A list of strings containing the course code, credits, and grade to be used in the code from lab 6
	'''

    student_transcript = []
    line_num = 0
    with open(filename, 'r') as file:
        for line in file:
            line_num += 1
            if line_num <= 2:
                continue  # Skip the header line
            line_list = line.split("\t")
            registrations_used = line_list[2].strip()
            credits = line_list[4].strip()
            status = line_list[6].strip().lower()
            if registrations_used != "":
                student_transcript.append(registrations_used + " - " + credits + " - " + status)

    return student_transcript


def write_gen_ed_bins(student_id, course_bins):
    ''' write_gen_ed_bins takes in as input a student’s ID number and the previous student transcript file, and bins the courses to specific categories as strings.

    Parameters:
    Student ID(integer): An imputed value that's specific to an individual student 
    course_bins(string): The organized courses mapped to specific categories.
	
    Returns: None 
    '''
    with open(f"{student_id}_gen_ed_bins.txt", 'w') as file: #needs input of student ID to create a new file with the student ID and then the organized courses mapped to specific categories.
        for category in course_bins:
            file.write(category + "\n")

            for course in course_bins[category]:
                file.write(str(course[0]) + " - " + str(course[1]) + "\n") #needs to be in string format to be written to the file.


#These 4 functions below are from lab 6 that needs to be used in lab 7


def parse_course_record(course_string):  #part 1, cleans string and puts into a dictionary for functions below to use.
    '''Parse_course_record breaks up the provided transcripts from a string into a dictionary with multiple keys
    Parameter: 
    Course_string(string): The courses taken within the transcript

    Return: 
    A dictionary with the string split up in the “keys: 'code', 'name', 'credits', and 'status'.''' 

    #cleaning string based on return format above. Making sure each part is consitent, and credits is stored as an integer. 
    course_parts = course_string.split(" - ")

    course_code = course_parts[0].strip().upper().replace(" ", "-")
    course_name = course_parts[1].strip().title()
    course_credits = int(course_parts[2].strip())
    course_status = course_parts[3].strip().lower()

    course_record = {
        'code': course_code,
        'name': course_name,
        'credits': course_credits,
        'status': course_status
    }

    return course_record


def audit_credits(student_bins): #calculates the total amount of completed credits from Gen ED. Specifically lists the completed credits per category.
    '''audit_credits calculates the total amount of completed credits from Gen ED. Specifically lists the completed credits per category.

    Parameter:
    Student_bins(dict): This separates the categorical names(keys) within Gen ED and assigns the total amount for each category (starting at 0).

    Return:
    A dictionary containing the Gen ED keys (categorized and uncategorized), and the values of the total amount of completed credits'''
    credit_count = {}

    for category in student_bins:
        credit_count[category] = 0 #default value for each category is 0

    for category, courses in student_bins.items():
        for course_code, credits in courses:
            credit_count[category] += credits

    return credit_count

def bin_student_course(transcript, gen_ed_mapping): #Creates a dictionary where the keys for Gen ED keys are the categories and the values are the tuples (code, credits)
    '''bin_student_course creates a dictionary where the keys for Gen ED keys are the categories and the values are the tuples (code, credits)

    Parameter:
    transcript(string): A long string containing the class name, code, and credits
    gen_ed_mapping(dictionary): This is used to map the string to each category. 
    
    Return:
    A dictionary with the keys being the Gen ED category and the values are tuples containing the class code and credits.'''

    student_bins = {}
    for category in gen_ed_mapping:
        student_bins[category] = []
    student_bins["Uncategorized"] = []

    for course_string in transcript: #Processing each course in the transcript, parsing it, and then checking if it is completed. If completed, it will be categorized and added to the student_bins dictionary.
        course = parse_course_record(course_string)
        course_code = course['code']
        course_credits = course['credits']
        course_status = course['status']
        if course_status == "completed":
            category = get_gen_ed_category(course_code, gen_ed_mapping)
            student_bins[category].append((course_code, course_credits))

    return student_bins

def get_gen_ed_category(course_code, gen_ed_mapping): #Finds the category of the course based on the mapping provided. If not found, returns Uncategorized.
    '''get_gen_ed_category determines what the course provides applies to within the Gen ED requirements.

    Parameters: 
    course_code(string): The course main ID code to locate whether it applies to the requirements or not
    gen_ed_mapping(dictionary): Based on the input, returns the values associated or Uncategorized

    Return: The category associated with the string or Uncategorized'''

    for category, courses in gen_ed_mapping.items():
        if course_code in courses:
            return category
        else: continue
    return "Uncategorized"


def main():
    transcript_input_file = input("Please enter the name of the transcriptinput file (including .tsv): ")
    student_id = input("Please enter the student ID: ")
    mapping_input_file = input("Please enter the name of the mapping input file (including .tsv): ")

    #unit test 1, for read_gen_ed_mapping function, inputting example from director and then should return a dictionary with the keys being the categories and the values being a list of course codes. 
    #test_gen_ed_mapping = read_gen_ed_mapping("Isom_Lab7_Test_Catalog - Sheet1.tsv")
    #expected = {
        #"Communication & Expression (CE)": [
          #  "ARTH-204",
           # "COMM-353"
        #],
       # "Creativity & Innovation (CI)": [
           # "ART-133",
           # "CS-210"
       # ]
   # }
   # print("expected result:\n", expected)
   #print("actual result:\n", test_gen_ed_mapping)

   #unit test 2, for read_student_transcript function, inputting example from director and then should return a list of strings containing the course code, credits, and grade to be used in the code from lab 6
    #test_read_student_transcript = read_student_transcript("Isom_Lab7_Test_Catalog - Sheet2.tsv")
    #expected = ["WR 121Z-Composition 1 - 3 - Completed", "ES 103-intro to Env Sci: social Science - 4 - completed", "MTH 112 - Precalculus II: Elementary Fun - 4 - In progress"]
    #print("expected result:\n", expected)
    #print("actual result:\n", test_read_student_transcript)

   #unit test 3, for write_gen_ed_bins function, inputting example from director and then should create a file with the courses binned to specific categories.
    #gen_ed_mapping = read_gen_ed_mapping("Isom_Lab7_Test_Catalog - Sheet1.tsv")
    #student_transcript = read_student_transcript("Isom_Lab7_Test_Catalog - Sheet2.tsv")
    #course_bins = bin_student_course(student_transcript, gen_ed_mapping)
    #test_write_gen_ed_bins = write_gen_ed_bins(student_id, course_bins)
    #print("Gen Ed bins have been written to the file:", f"{student_id}_gen_ed_bins.txt" " given the following student ID input:", student_id)
    #with open(f"{student_id}_gen_ed_bins.txt", 'r') as file:
        #print(file.read())

    gen_ed_mapping = read_gen_ed_mapping(mapping_input_file)
    student_transcript = read_student_transcript(transcript_input_file)

    course_bins = bin_student_course(student_transcript, gen_ed_mapping)

    write_gen_ed_bins(student_id, course_bins)

    credit_totals = audit_credits(course_bins)
    overall_credits = sum(credit_totals.values())

    print("\nFull Benchmark Example:")

    print("\nBinned Courses:\n")
    for category, courses in course_bins.items():
        print(f"{category}: {courses}")

    print("\nAudit Totals:\n")
    for category, total in credit_totals.items():
        print(f"{category}: {total}")

    print(f"\nOverall Completed Credits: {overall_credits}")
    with open(f"{student_id}_gen_ed_bins.txt", 'r') as file:
        print(file.read())


main()

