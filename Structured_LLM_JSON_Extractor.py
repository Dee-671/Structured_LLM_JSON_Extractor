
from getpass import getpass
from google import genai
from pydantic import BaseModel, Field
from typing import Optional

# Gemini API connection
API_KEY = getpass("Enter Gemini API Key: ")
client = genai.Client(api_key=API_KEY)

# Invoice schemas
class InvoiceItem(BaseModel):
    description: str
    quantity: Optional[float] = None
    unit_price: Optional[float] = None
    amount: Optional[float] = None

class InvoiceData(BaseModel):
    invoice_number: Optional[str] = None
    invoice_date: Optional[str] = None
    vendor_name: Optional[str] = None
    customer_name: Optional[str] = None
    items: list[InvoiceItem] = Field(default_factory=list)
    subtotal: Optional[float] = None
    tax: Optional[float] = None
    total_amount: Optional[float] = None

# Resume schema
class ResumeData(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    skills: list[str] = Field(default_factory=list)
    education: list[str] = Field(default_factory=list)
    experience: list[str] = Field(default_factory=list)

# Few-shot prompt templates
PROMPT_TEMPLATES = {
    "invoice": """
    Extract invoice information accurately.

    Example:
    Input: Invoice No: INV-101, Vendor: ABC Store, Total: 1500
    Output: {"invoice_number":"INV-101","vendor_name":"ABC Store", "total_amount":1500}

    Extract invoice number, date, vendor, customer, items, subtotal, tax and total amount.
    Use null for missing optional values. Do not invent information.

    Document:
    {document_text}
    """,
    "resume": """
    Extract resume information accurately.

    Example:
    Input: Name: Rahul Sharma, Email: rahul@gmail.com, Skills: Python, HTML
    Output: {"name":"Rahul Sharma","email":"rahul@gmail.com", "skills":["Python","HTML"]}

    Extract name, email, phone, skills, education and experience.
    Use empty lists for missing list fields. Use null for missing optional fields. 
    Do not invent information.

    Document:
    {document_text}
    """
}

def create_prompt(document_text, document_type):
    if document_type not in PROMPT_TEMPLATES:
        raise ValueError("Unsupported document type")
    return PROMPT_TEMPLATES[document_type].format(document_text=document_text)

def extract_information(document_text, document_type):
    if document_type == "invoice":
        schema = InvoiceData
    elif document_type == "resume":
        schema = ResumeData
    else:
        raise ValueError("Document type must be invoice or resume")

    prompt = create_prompt(document_text, document_type)

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={
            "response_mime_type": "application/json",
            "response_schema": schema
        }
    )
    return schema.model_validate_json(response.text)

def safe_extract_information(document_text, document_type):
    try:
        result = extract_information(document_text, document_type)
        print("\nExtraction successful!")
        print(result.model_dump_json(indent=2))
        return result
    except Exception as error:
        print("Processing or validation error:", error)
        return None

if __name__ == "__main__":
    print("STRUCTURED LLM JSON EXTRACTOR")
    print("1. Invoice")
    print("2. Resume")

    choice = input("Select document type (1 or 2): ")
    document_type = {"1": "invoice", "2": "resume"}.get(choice)

    if document_type:
        print("Paste document text. Enter END on a new line when finished:")
        lines = []
        while True:
            line = input()
            if line.strip() == "END":
                break
            lines.append(line)

        document_text = "\n".join(lines)
        if document_text.strip():
            safe_extract_information(document_text, document_type)
        else:
            print("No document text provided.")
    else:
        print("Invalid choice!")
