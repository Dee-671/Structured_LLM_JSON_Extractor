
from getpass import getpass
from google import genai
from pydantic import BaseModel, Field, ValidationError
from typing import Optional

# 1. Gemini API connection
API_KEY = getpass("Enter Gemini API Key: ")
client = genai.Client(api_key=API_KEY)

# 2. Invoice schema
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

                                                # 3. Resume schema
                                                class ResumeData(BaseModel):
                                                    name: Optional[str] = None
                                                        email: Optional[str] = None
                                                            phone: Optional[str] = None
                                                                skills: list[str] = Field(default_factory=list)
                                                                    education: list[str] = Field(default_factory=list)
                                                                        experience: list[str] = Field(default_factory=list)

                                                                        # 4. Parameterized prompts
                                                                        PROMPT_TEMPLATES = {
                                                                            "invoice": """
                                                                            Extract invoice number, date, vendor, customer,
                                                                            items, subtotal, tax and total amount.

                                                                            Extract only information present in the document.
                                                                            Do not invent missing details.
                                                                            Use null for missing optional values.

                                                                            Document:
                                                                            {document_text}
                                                                            """,

                                                                                "resume": """
                                                                                Extract name, email, phone, skills, education
                                                                                and work experience from this resume.

                                                                                Extract only available information.
                                                                                Do not invent missing details.

                                                                                Document:
                                                                                {document_text}
                                                                                """
                                                                                }

                                                                                def create_prompt(document_text, document_type):
                                                                                    if document_type not in PROMPT_TEMPLATES:
                                                                                            raise ValueError("Unsupported document type")

                                                                                                return PROMPT_TEMPLATES[document_type].format(
                                                                                                        document_text=document_text
                                                                                                            )

                                                                                                            # 5. Structured JSON extraction
                                                                                                            def extract_information(document_text, document_type):

                                                                                                                if document_type == "invoice":
                                                                                                                        schema = InvoiceData
                                                                                                                            elif document_type == "resume":
                                                                                                                                    schema = ResumeData
                                                                                                                                        else:
                                                                                                                                                raise ValueError("Document type must be invoice or resume")

                                                                                                                                                    prompt = create_prompt(document_text, document_type)

                                                                                                                                                        response = client.models.generate_content(
                                                                                                                                                                model="gemini-2.5-flash",
                                                                                                                                                                        contents=prompt,
                                                                                                                                                                                config={
                                                                                                                                                                                            "response_mime_type": "application/json",
                                                                                                                                                                                                        "response_schema": schema
                                                                                                                                                                                                                }
                                                                                                                                                                                                                    )

                                                                                                                                                                                                                        return schema.model_validate_json(response.text)

                                                                                                                                                                                                                        # 6. Error handling
                                                                                                                                                                                                                        def safe_extract_information(document_text, document_type):

                                                                                                                                                                                                                            try:
                                                                                                                                                                                                                                    result = extract_information(
                                                                                                                                                                                                                                                document_text, document_type
                                                                                                                                                                                                                                                        )

                                                                                                                                                                                                                                                                print("Extraction successful!")
                                                                                                                                                                                                                                                                        print(result.model_dump_json(indent=2))
                                                                                                                                                                                                                                                                                return result

                                                                                                                                                                                                                                                                                    except (ValueError, ValidationError) as error:
                                                                                                                                                                                                                                                                                            print("Input or validation error:", error)

                                                                                                                                                                                                                                                                                                except Exception as error:
                                                                                                                                                                                                                                                                                                        print("Processing error:", error)

                                                                                                                                                                                                                                                                                                            return None

                                                                                                                                                                                                                                                                                                            # 7. Main program
                                                                                                                                                                                                                                                                                                            if __name__ == "__main__":

                                                                                                                                                                                                                                                                                                                print("STRUCTURED LLM JSON EXTRACTOR")
                                                                                                                                                                                                                                                                                                                    print("1. Invoice extraction")
                                                                                                                                                                                                                                                                                                                        print("2. Resume extraction")

                                                                                                                                                                                                                                                                                                                            choice = input("Select document type (1 or 2): ")

                                                                                                                                                                                                                                                                                                                                document_type = {
                                                                                                                                                                                                                                                                                                                                        "1": "invoice",
                                                                                                                                                                                                                                                                                                                                                "2": "resume"
                                                                                                                                                                                                                                                                                                                                                    }.get(choice)

                                                                                                                                                                                                                                                                                                                                                        if document_type is None:
                                                                                                                                                                                                                                                                                                                                                                print("Invalid choice!")
                                                                                                                                                                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                                                                                                                                                                            print("Paste your document text below.")
                                                                                                                                                                                                                                                                                                                                                                                    document_text = input("Document: ")

                                                                                                                                                                                                                                                                                                                                                                                            safe_extract_information(
                                                                                                                                                                                                                                                                                                                                                                                                        document_text, document_type
                                                                                                                                                                                                                                                                                                                                                                                                                )
                                                                                                                                                                                                                                                                                                                                                                                            a
