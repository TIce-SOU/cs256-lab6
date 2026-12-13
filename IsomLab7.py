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
        for line in lines[1:]: #skip the first line since it is the header and not needed for the dictionary.
            print(line)
            line_list = line.split("\t")
            part1_cc = line_list[0]
            part2_cc = line_list[1]
            category = line_list[3]
            course_code = part1_cc + "-" + part2_cc
            
            #adding the course to the right category in the dictionary.
            if category not in gen_ed_mapping:
                gen_ed_mapping[category] = []
            
            gen_ed_mapping[category].append(course_code)
    return gen_ed_mapping



def main():
    transcript_input_file = input("Please enter the name of the transcriptinput file (including .tsv): ")
    student_id = input("Please enter the student ID: ")

    #unit test for read_gen_ed_mapping function, inputting example from director and then should return a dictionary with the keys being the categories and the values being a list of course codes. 
    test_gen_ed_mapping = read_gen_ed_mapping("Isom_Lab7_Test_Catalog - Sheet1.tsv")
    expected = {
        "Communication & Expression (CE)": [
            "ARTH-204",
            "COMM-353"
        ],
        "Creativity & Innovation (CI)": [
            "ART-133",
            "CS-210"
        ]
    }
    print("expected result:\n", expected)
    print("actual result:\n", test_gen_ed_mapping)

main()



