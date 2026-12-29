# --- Global Variables ---
from dataclasses import dataclass, field

# - Sender -

S_NAME = r"Max Geschäftsmann"
S_COMPANY = r"ACME GmbH"
S_STREET = r"Industrie str. 123"
S_TOWN = r"10115 Berlin"
S_EMAIL = r"info@acme.de"
S_TAX_NO = r"DE123456789"

# - Environment config -

JSON_PATH = r"./values.json"
OUTPUT_PATH = r"../latex/"
LOGO_PATH = r"../figures/"
LOGO_NAME = r"acme_logo.png" # filename of logo


### Do Not touch these below unless you know coding and want to modify the product list


# - Product Class -

@dataclass
class Product:
    product: str = "" # product name
    product_id: str = "" # product number / ID (DOC_ID is being appended here)
    variation: str = "" # customization details to product
    amount: int = 1 # leave 0 to make this product invisible in the list
    price: float = -1.0 # price for one product

# - Payment Class

@dataclass
class PaymentMethod: # ideal would be type set but it doesnt work with json, so just bools
    paypal: bool = True
    bank: bool = True
    revolut: bool = True

# - Document Class -

@dataclass
class Document:
    # - Recipient - 
    r_name: str = ""
    r_info: str = "" # additional address information or company
    r_street: str = ""
    r_town: str = ""
    r_country: str = ""
    # - Environment config -
    doc_id: int = 0 # ID of quote / invoice
    is_quote: bool = True # else invoice
    payment_method: PaymentMethod = field(default_factory=PaymentMethod)
    # for quote
    q_fixed_price: bool = True
    q_price_cap: float = -1.0 # ignored if q_fixed_price = True
    q_lead_time: str = ""
    # for invoice
    i_payment: float = -1.0 # how much has the recipient already paid
    product_list: list[Product] = field(default_factory=list[Product])

DOC: Document | None = None # globally used variable for configs