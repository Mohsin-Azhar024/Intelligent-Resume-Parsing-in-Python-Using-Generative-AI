# Intelligent Resume Parser with Generative AI

A Flask web app that turns an unstructured resume (PDF or DOCX) into clean, structured data using Google Gemini.

![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-3.0-000000?logo=flask&logoColor=white) ![Google Gemini](https://img.shields.io/badge/Google-Gemini-4285F4?logo=google&logoColor=white)

## Overview

Resumes come in many layouts, which makes rule-based extraction fragile. This app extracts the text of an uploaded resume, asks a large language model for a fixed JSON structure, and shows the result in the browser. Job seekers can use it to see how well software can read their resume.

## Features

- Upload of PDF and DOCX files, with a file type check
- Text extraction with pypdf and python-docx
- Prompt that requests a fixed JSON schema from the model
- Clean-up of Markdown formatting in the model response before parsing
- Fallback that returns an error and the raw response if the JSON is invalid
- Full name split into first, middle and last name

## Extracted fields

| Field | Format |
| --- | --- |
| First, middle and last name | Text |
| Email ID | Text |
| GitHub portfolio and LinkedIn ID | Text |
| Employment details | List of designation, duration and organization |
| Technical skills | Comma-separated text |
| Soft skills | List |

## How it works

```mermaid
flowchart LR
    A[PDF or DOCX upload] --> B[Text extraction]
    B --> C[Gemini prompt with JSON schema]
    C --> D[Clean-up and JSON parsing]
    D --> E[Result page]
```

## Project structure

| Path | Purpose |
| --- | --- |
| app.py | Flask routes, file upload and text extraction |
| resumeparser.py | Gemini prompt, response parsing and output format |
| templates/ | HTML user interface |
| config.yaml | API key setting (placeholder only) |

## Getting started

1. Clone the repository

```bash
git clone https://github.com/Mohsin-Azhar024/Intelligent-Resume-Parsing-in-Python-Using-Generative-AI.git
cd Intelligent-Resume-Parsing-in-Python-Using-Generative-AI
```

2. Install the dependencies

```bash
pip install flask pypdf python-docx pyyaml google-generativeai
```

3. Add your Gemini API key to config.yaml, and never commit a real key

```yaml
GEMINI_API_KEY: "your-api-key"
```

4. Start the app and open http://localhost:8000

```bash
python app.py
```

The model name is set in resumeparser.py. If that model is no longer available for your key, replace it with a current Gemini model.

## Privacy

Uploaded resumes are saved locally in the uploads folder, and their text is sent to the Google Gemini API. The app runs in Flask debug mode and is meant for local use.

## Author

**Malik Mohsin Azhar**
M.Sc. Digital Sciences student, TH Köln
GitHub: [Mohsin-Azhar024](https://github.com/Mohsin-Azhar024)
