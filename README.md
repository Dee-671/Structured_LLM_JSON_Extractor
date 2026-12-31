
# Structured LLM Prompt Pipeline & JSON Extractor

## Project Overview
This project uses Google's Gemini AI to extract
structured information from unstructured documents
such as invoices and resumes.

## Features
- Invoice information extraction
- Resume information extraction
- Parameterized prompt templates
- Few-shot prompting
- Structured JSON generation
- Pydantic data validation
- Error handling

## Technologies Used
- Python 3
- Google Gemini API
- Google GenAI SDK
- Pydantic
- Google Colab

## How It Works
1. Accepts unstructured document text.
2. Selects the appropriate prompt template.
3. Sends the prompt to Gemini AI.
4. Generates structured JSON.
5. Validates the JSON using Pydantic.
6. Displays the extracted information.

## How to Run
1. Install required libraries.
2. Configure your Gemini API key.
3. Define the Pydantic schemas.
4. Create the prompt templates.
5. Run the extraction pipeline.
6. Test using sample invoices and resumes.

## Author
Deepti
