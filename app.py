import os
import tempfile

from docx import Document
from flask import Flask, render_template, request
from pypdf import PdfReader

from resumeparser import ats_extractor

ALLOWED_EXTENSIONS = {"pdf", "docx"}

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB upload limit


@app.route("/")
def index():
    return render_template("index.html", data={})


@app.route("/process", methods=["POST"])
def process_resume():
    upload = request.files.get("pdf_doc")
    if upload is None or upload.filename == "":
        return "No file selected.", 400

    extension = upload.filename.rsplit(".", 1)[-1].lower()
    if extension not in ALLOWED_EXTENSIONS:
        return "Invalid file format. Please upload a PDF or Word (DOCX) document.", 400

    try:
        resume_text = extract_text(upload, extension)
    except Exception:
        app.logger.exception("Could not read the uploaded file")
        return "The file could not be read. Please try another PDF or DOCX file.", 400

    if not resume_text.strip():
        return "No text found. Scanned documents are not supported.", 400

    try:
        data = ats_extractor(resume_text)
    except Exception:
        app.logger.exception("Resume extraction failed")
        return "The resume could not be processed. Please try again later.", 502

    return render_template("index.html", data=data)


def extract_text(upload, extension):
    """Read the text of an upload through a temporary file that is always deleted."""
    file_descriptor, path = tempfile.mkstemp(suffix=f".{extension}")
    os.close(file_descriptor)

    try:
        upload.save(path)
        if extension == "pdf":
            with open(path, "rb") as file:
                return " ".join(page.extract_text() or "" for page in PdfReader(file).pages)
        return " ".join(paragraph.text for paragraph in Document(path).paragraphs)
    finally:
        os.remove(path)


if __name__ == "__main__":
    app.run(port=8000)
