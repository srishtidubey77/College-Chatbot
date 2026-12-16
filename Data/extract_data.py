
import fitz
import os

# PDF file name
pdf_file = "data/collegefeesstructure.pdf"

# Check if PDF exists
if not os.path.exists(pdf_file):
    print("PDF file not found!")
    exit()

# Open PDF
pdf = fitz.open(pdf_file)

# Create output text files
with open("college_fee_data.txt", "w", encoding="utf-8") as output:
    
    print("Extracting College Fee Information...\n")

    # Read every page
    for page_number, page in enumerate(pdf, start=1):

        print("Extracting Page:", page_number)

        # Extract text
        text = page.get_text("text", sort=True)

        # Write page number and extracted text
        output.write("\n")
        output.write("=" * 50)
        output.write(f"\nPAGE NUMBER: {page_number}\n")
        output.write("=" * 50)
        output.write("\n")
        output.write(text)
        output.write("\n")

pdf.close()

# Read extracted information
with open("college_fee_data.txt", "r", encoding="utf-8") as file:
    content = file.read()

# Find important fee-related information
keywords = [
    "MCA",
    "MBA",
    "ENGG",
    "ME",
    "Tuition Fee",
    "Development Fee",
    "Total Fee",
    "Academic Year",
    "Proposed fee"
]

# Save important lines separately
with open("important_fee_details.txt", "w", encoding="utf-8") as output:

    for line in content.splitlines():

        if any(word.lower() in line.lower() for word in keywords):
            output.write(line + "\n")

print("\nPDF EXTRACTION COMPLETED!")
print("Total Pages:", 8)
print("Files created:")
print("1. college_fee_data.txt")
print("2. important_fee_details.txt")
