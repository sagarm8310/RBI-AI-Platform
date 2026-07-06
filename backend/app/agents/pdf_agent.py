import fitz


class PDFAgent:

    @staticmethod
    def extract_text(pdf_path: str):
        """
        Extracts all text from the PDF as a single string.
        (Used for backward compatibility)
        """

        document = fitz.open(pdf_path)

        extracted_text = ""

        for page in document:
            extracted_text += page.get_text()

        document.close()

        return extracted_text

    @staticmethod
    def extract_chunks(pdf_path: str, pages_per_chunk: int = 3):
        """
        Extracts the PDF into chunks based on page count.

        Example:
        pages_per_chunk = 3

        Pages:
        1-3  -> Chunk 1
        4-6  -> Chunk 2
        7-9  -> Chunk 3
        """

        document = fitz.open(pdf_path)

        # Store total pages BEFORE closing the document
        total_pages = len(document)

        chunks = []
        current_chunk = ""

        for page_number, page in enumerate(document):

            current_chunk += page.get_text()

            # Every N pages, save the chunk
            if (page_number + 1) % pages_per_chunk == 0:
                chunks.append(current_chunk)
                current_chunk = ""

        # Add remaining pages (if any)
        if current_chunk.strip():
            chunks.append(current_chunk)

        document.close()

        print(f"\nTotal Pages  : {total_pages}")
        print(f"Total Chunks : {len(chunks)}")

        return chunks