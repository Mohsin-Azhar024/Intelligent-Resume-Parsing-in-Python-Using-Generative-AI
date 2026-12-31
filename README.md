# Resume Parser with Generative AI

![Resume Parser web app](Gemini_Generated_Image_ddd23e219c6071d9.jpeg)

A Flask web app that turns a resume (PDF or DOCX) into structured data with Google Gemini.

## How it works

```mermaid
flowchart LR
    A[PDF or DOCX upload] --> B[Text extraction]
    B --> C[Gemini prompt with JSON structure]
    C --> D[Check and format JSON]
    D --> E[Editable result page]
```

The result page shows name, email, GitHub, LinkedIn, employment history, technical skills and soft skills.

## Technical details

- File type check and a 5 MB upload limit
- Text extraction with pypdf and python-docx
- JSON output requested from the model and checked before use
- Uploaded files are deleted straight after reading
- The API key comes from an environment variable and is never stored in the code

## Project structure

| Path | Purpose |
| --- | --- |
| `app.py` | Routes, upload check and text extraction |
| `resumeparser.py` | Prompt, Gemini request and output format |
| `templates/index.html` | Upload form and result page |

## Getting started

```bash
git clone https://github.com/Mohsin-Azhar024/Intelligent-Resume-Parsing-in-Python-Using-Generative-AI.git
cd Intelligent-Resume-Parsing-in-Python-Using-Generative-AI
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
export GEMINI_API_KEY="your-key"   # Windows PowerShell: $env:GEMINI_API_KEY="your-key"
python app.py
```

Then open http://localhost:8000.

To use another model, set `GEMINI_MODEL`. The default is `gemini-3.8-flash`.

## Privacy

The resume text is sent to the Google Gemini API. Use invented resumes for testing.

## Known limitations

- Scanned documents without a text layer are not supported.
- "Save Changes" does not store the data yet.
- Results come from a language model and can be incomplete or wrong.

## Author

**Malik Mohsin Azhar**
M.Sc. Digital Sciences student, TH Köln
GitHub: [Mohsin-Azhar024](https://github.com/Mohsin-Azhar024)
