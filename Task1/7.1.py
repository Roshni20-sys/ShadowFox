#1. student_marks.csv contains the marks and other details for some students.
# Write a python program to:
# 1. Open the file in read mode
# 2. Create a dictionary from the given data
# 3. Add a new field to the dictionary total\_marks and store the total marks of
# the students.
# 4. Add a new field to the dictionary Average and store the average marks of the
# students.
# 5. Create a new file and write this information to the new file
# (https://www.kaggle.com/arunkumar413/studentmarks)


import csv

# 2. Create a dictionary from the given data
dictionary = {}

# 1. Open the file in read mode
with open('Task1/student_marks.csv', 'r') as file:
    reader = csv.reader(file)
    header = next(reader)  # skip header

    for row in reader:
        name = row[0]
        
        # Create a dictionary entry for each student with all their data
        student_data = {}
        # Map header fields to row values (skip empty first header column)
        for i, field in enumerate(header):
            if field:  # Skip empty header field
                # Map header index to row index (header[1] -> row[1], header[2] -> row[2], etc.)
                row_index = i
                if row_index < len(row):
                    student_data[field] = row[row_index]
        
        # Get marks (start from index 3 which corresponds to subject marks)
        # Filter out empty strings before converting to int
        marks = [int(x) for x in row[3:] if x.strip()]
        
        # 3. Add a new field to the dictionary total_marks
        total_marks = sum(marks)
        student_data['total_marks'] = total_marks
        
        # 4. Add a new field to the dictionary Average
        average_marks = total_marks / len(marks) if len(marks) > 0 else 0
        student_data['Average'] = average_marks
        
        dictionary[name] = student_data

# 5. Create a new file and write this information to the new file
with open('Task1/7.1_solution.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    
    # Write header with new fields (keep empty first column to match original structure)
    new_header = header + ['total_marks', 'Average']
    writer.writerow(new_header)
    
    # Write each student's data
    for name, student_data in dictionary.items():
        # Start with name, then add all other fields
        row_data = [name]
        for field in header[1:]:  # Skip empty first header field
            row_data.append(student_data.get(field, ''))
        row_data.append(student_data.get('total_marks', ''))
        row_data.append(student_data.get('Average', ''))
        writer.writerow(row_data)
