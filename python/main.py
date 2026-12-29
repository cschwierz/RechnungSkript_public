# --- Imports ---

import json
import os
from dataclasses import dataclass, field, asdict
from dacite import from_dict
from pylatex import Command, Document as LatexDocument, Package, MultiColumn, Tabular, MiniPage
from pylatex.utils import NoEscape, bold
from pylatex.table import LongTabularx
import config as cfg
import quote_de
import invoice_de

# --- Config ---
# from config.py

# --- Classes ---
# from config.py

# --- Load JSON ---

def load_json(json_path: str) -> cfg.Document:
    with open(json_path, "r", encoding="utf-8") as file:
        json_input = file.read()

    json_data = json.loads(json_input)

    return from_dict(cfg.Document, json_data["document"])


# --- Helper Functions ---

def parse_s_address():

    s_address = f"""{cfg.S_NAME}
{cfg.S_COMPANY}
{cfg.S_STREET}
{cfg.S_TOWN}"""
    return s_address


def parse_r_address():

    r_address = f"""{cfg.DOC.r_name}
{cfg.DOC.r_info}
{cfg.DOC.r_street}
{cfg.DOC.r_town}
"""
    if cfg.DOC.r_country:
        r_address += cfg.DOC.r_country

    return r_address


# For Product List
class Xltabular(LongTabularx):
    _latex_name = "xltabular"
    packages = [Package("xltabular")]


# --- Build from JSON ---

def from_json():
    print("Loading values.json")
    cfg.DOC = load_json(cfg.JSON_PATH)

    if cfg.DOC.is_quote:
        filename = f"Angebot_{cfg.DOC.doc_id}.pdf"
    else:
        filename = f"Rechnung_{cfg.DOC.doc_id}.pdf"

    full_path = os.path.join(cfg.OUTPUT_PATH, filename)

    if os.path.isfile(full_path):
        answer = input("File already exists! Do you want to overwrite it? (y/n)").lower()

        if answer == "n":
            print("Returning...\n")
            return

    if cfg.DOC.is_quote:
        print("Building Quote from JSON...")
        quote_de.make_quote()
    else:
        print("Building Invoice from JSON...")
        invoice_de.make_invoice()


# --- LaTeX Quote ---
# from quote_de.py


# --- LaTeX Invoice ---
# from invoice_de.py


# --- Main ---

def main():
    print("This is RechnungSkript. Its building Quotes and Invoices in german letter format (DIN 5008) for small Businesses 'Kleinunternehmer'.\n")

    while True:
        answer = input("Do you want to build from JSON? (y/n): ").lower()

        if answer == "y":
            from_json()
            break

        elif answer == "n":
            print("You answered NO! filling out values in terminal will be implemented soon...")
            break

        else:
            print("Invalid answer.")

    print("Closing RechnungSkript. Good Bye")


if __name__ == "__main__":
    main()


# --- Examples for PyLaTeX ---

# Command with arguments and options:
    #latex.append(Command("begin", "letter", extra_arguments=["test one more tuple", "test two more tuple"])) #list for multiple
    #latex.append(Command("begin", ["letter", "test one more tuple", "test two more tuple"]))
    #latex.append(NoEscape(r"\begin{letter}{Max Musterkunde\newline Musterstraße 1\newline 12345 Berlin}"))

# \n and \newline | NoEscape
    #latex.append("""line zero
    # line one
    # line two""")
    # makes:
    #line zero\newline%
    #line one\newline%
    #line two%

    #latex.append(NoEscape("""line zero
    # line one
    # line two"""))
    # makes:
    #line zero
    # line one
    # line two%

    #latex.append("line zero\nline one\nline two")
    # makes:
    #line zero\newline%
    #line one\newline%
    #line two%

    #latex.append(NoEscape("line zero\nline one\nline two"))
    # makes:
    #line zero
    # line one
    # line two%

# concatenate different types of strings (normal text and latex commands)

    #latex.append("line zero" + bold("line one") + "line two")
    # and
    #latex.append(f"line zero \\textbf{{line one}} line two")
    # makes:
    #line zero\textbackslash{}textbf\{line one\}line two%

    #latex.append(NoEscape("line zero" + bold("line one") + "line two"))
    # and
    #latex.append(NoEscape(f"line zero \\textbf{{line one}} line two"))
    # makes:
    # line zero\textbf{line one}line two%

    # with multi lines: (note the use and placements of "" to maintain the linebreaks)
    # latex.preamble.append(NoEscape(r"""
    # \address{
    #     \begin{wrapfigure}{r}{4cm}
    #         \vspace{-1em}
    #         \includegraphics[width=4cm]""" + f"{{{cfg.LOGO_NAME}}}" + r"""
    #     \end{wrapfigure}"""))
