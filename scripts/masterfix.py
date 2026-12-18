import os
import comtypes.client

# Ask user for path
path = input("Enter a path: ")

# Define function to convert Word document to PDF
def convert_to_pdf(filepath):
    # Open Word application
    word = comtypes.client.CreateObject('Word.Application')
    word.Visible = False

    # Open document and save as PDF
    doc = word.Documents.Open(filepath)
    pdf_path = os.path.splitext(filepath)[0] + ".pdf"
    doc.SaveAs(pdf_path, FileFormat=17)
    doc.Close()

    # Quit Word application
    word.Quit()

# Walk through subdirectories and convert Word files to PDFs
for root, dirs, files in os.walk(path):
    for dirname in dirs:
        if dirname == "master":
            for filename in files:
                if filename.endswith(".docx"):
                    filepath = os.path.join(root, dirname, filename)
                    convert_to_pdf(filepath)
