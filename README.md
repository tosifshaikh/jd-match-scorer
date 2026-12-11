# Job Description Match Scorer

A Streamlit application that compares a PDF resume with a job description and uses a Groq-hosted AI model to produce a match score and identify important keywords or skills missing from the resume.

## Screen Shot
![Screenshot](screenshots/screenshot.png)

## Table of Contents

- [Installation](#installation)
- [Usage](#usage)
- [Features](#features)
- [Configuration](#configuration)
- [License](#license)

## Installation

### Prerequisites

- Python 3.9 or newer
- A [Groq API key](https://console.groq.com/)

### Set Up the Project

1. Clone or download this repository.

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   ```

   On Windows:

   ```bash
   .venv\Scripts\activate
   ```

   On macOS or Linux:

   ```bash
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Configure your Groq API key as described in [Configuration](#configuration).

## Usage

Start the Streamlit application:

```bash
streamlit run app.py
```

Then:

1. Open the local URL displayed by Streamlit.
2. Upload a resume in PDF format.
3. Paste the job description into the text area.
4. Select **Analyze Match**.

The application displays a score from 0 to 100, a list of missing keywords, and the raw model response. If the PDF contains no extractable text, the application reports that it may be a scanned image.

## Features

- PDF resume text extraction with `pdfplumber`
- Resume-to-job-description comparison through the Groq API
- Match score displayed on a 0–100 scale
- Missing keyword and skill identification
- Responsive display of missing keywords in three columns
- Raw AI response available in an expandable section
- Validation for missing inputs, empty PDFs, malformed responses, rate limits, and API errors

## Configuration

The application expects a Groq API key in Streamlit's secrets. Create `.streamlit/secrets.toml` in the project directory:

```toml
GROQ_API_KEY = "your-groq-api-key"
```

Do not commit this file or expose your API key in source control.

The application currently uses the Groq-hosted model `openai/gpt-oss-120b`. The model name and API endpoint are defined in `utils.py`.

## License

No license has been specified for this project. All rights are reserved by the project owner unless a license is added.
