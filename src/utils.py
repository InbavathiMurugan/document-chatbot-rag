import os


def get_pdf_files(folder):

    pdf_files = []

    for file in os.listdir(folder):
        if file.endswith(".pdf"):
            pdf_files.append(
                os.path.join(folder, file)
            )

    return pdf_files