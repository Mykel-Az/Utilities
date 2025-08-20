
def Save_document(filename: str, document_content: str):
    """ Helps to save to text to a document or txt file """

    try:
        with open(filename, "w") as file:
            file.write(document_content)
        print(f"\n Document has been saved to: {filename}")
        return f"Document has been saved successfully to '{filename}'."
    except Exception as e:
        return F"Error saving document: {str(e)}"