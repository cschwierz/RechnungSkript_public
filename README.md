This Repro makes german quotes and invoices in the DIN 5008 format as PDF files. (Specialized for "Kleinunternehmen"). It utilizes LaTeX / PyLaTeX to build the Document, a JSON file for the input values, and a python script to run everything with UV (Python 3.11).

# Installation

Installation on Windows:

- Clone this Repository

> open a Terminal in your desired Folder and enter `git clone https://github.com/cschwierz/RechnungSkript_public.git`

- Install UV (Python package and project manager) https://docs.astral.sh/uv/

> install dependencies:

> ```
> bash
> cd python
> uv sync
> ```

- Install Perl for PyLaTeX https://www.perl.org/get.html

- Install LaTeX for individually Building Documents https://www.latex-project.org/get/

# Configuration

## Configuring Sender

One-time Configuration for sender.

- Overall Sender Info is in `python/config.py`

- **Payment methods** and **Terms and Conditions** are in the Python scripts `python/quote_de.py` and `python/invoice_de.py`

## Configuring Document and Recipient

Document and Recipient Configuration for each Document

Recipient Info, Document Setup and Product List is in `python/values.py`

a template and example are given in `/template`

*write explicit description of values.py here*

# Usage

After Configuring the Sender...

- First populate the `values.json` file. Copy the content from `template/template.json` to start fresh. Use the *non existing* description above or the `template/example_values.json` for guidance. Dont forget to save `values.json`

- Open a Terminal in the `python/` folder. and run the python script with UV: `uv run main.py`

- The CLI will guide you step by step through building the Document.

- The Program creates a .pdf file (the final Document) and a .tex file (the LaTeX file of the Document). The Output will be written in `latex/`.

- Post changes can be made on the .tex file. To update the .pdf with these changes, open a Terminal in the `latex/` folder and run `pdflatex *filename.tex*`. (Dont forget to save the .tex before running the command)

Work in Progress...

todo:

- english version
- readme
- CLI for JSON way and Terminal Way
- upload to git as anonyme version