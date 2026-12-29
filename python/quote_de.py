# --- Imports ---

from pylatex import Command, Document as LatexDocument, Package, MultiColumn, Tabular, MiniPage
from pylatex.utils import NoEscape, bold
import config as cfg
import main


# --- LaTeX Quote ---

def make_quote():
    sum = 0
### Latex Preamble
    latex = LatexDocument(
        default_filepath=cfg.OUTPUT_PATH+f"Angebot_{cfg.DOC.doc_id}",
        documentclass="dinbrief",
        document_options=["12pt", "a4paper"],
    )
###
    latex.packages.append(Package("fontenc", options="T1"))
    latex.packages.append(Package("babel", options="ngerman"))
    latex.packages.append(Package("lmodern"))
    latex.packages.append(Package("graphicx"))
    latex.packages.append(Package("wrapfig"))
    latex.packages.append(Package("xltabular"))
    latex.packages.append(Package("hyperref"))
###
    latex.preamble.append(Command("hypersetup", NoEscape(f"pdftitle={{Angebot}}, pdfauthor={{{cfg.S_COMPANY}}}")))
    latex.preamble.append(Command("renewcommand", [NoEscape(r"\familydefault"), NoEscape(r"\sfdefault")]))
    latex.preamble.append(Command("graphicspath", NoEscape(f"{{{cfg.LOGO_PATH}}}")))

    latex.preamble.append(NoEscape(r"""
\address{
    \begin{wrapfigure}{r}{4cm}
        \vspace{-1em}
        \includegraphics[width=4cm]""" + f"{{{cfg.LOGO_NAME}}}" + r"""
    \end{wrapfigure}"""))
    latex.preamble.append(main.parse_s_address())
    latex.preamble.append(Command("vspace", "1.5em"))
    latex.preamble.append(Command("newline"))
    latex.preamble.append(f"E-Mail: {cfg.S_EMAIL}\nUSt-ID-Nr.: {cfg.S_TAX_NO}")
    latex.preamble.append(NoEscape(r"}"))

    latex.preamble.append(Command("subject", bold(f"Angebot Nr. {cfg.DOC.doc_id}", escape=False)))
    latex.preamble.append(Command("nowindowrules"))
###
    latex.append(Command("begin", "letter", extra_arguments=main.parse_r_address()))
    latex.append(Command("opening", "Sehr geehrter Kunde,"))
    latex.append(NoEscape(r"""vielen Dank für Ihre Anfrage.\newline
Gerne präsentiere ich Ihnen folgendes Angebot für die gewünschten Produkte / Dienstleistungen:
"""))
### Product List
    with latex.create(main.Xltabular("@{}lllXlrr@{}", width_argument=NoEscape(r"\linewidth"))) as product_table:
        product_table.add_row([
            bold("Pos."), 
            bold("Produkt"), 
            bold("P.Nr."), 
            bold("Variation"), 
            bold("Menge"), 
            bold(r"\begin{tabular}[c]{@{}l@{}}Einzelpreis\\ in €\end{tabular}", escape=False), 
            bold(r"\begin{tabular}[c]{@{}l@{}}Gesamt\\ in €\end{tabular}", escape=False), ])
        product_table.add_hline()
        product_table.end_table_header()

        for i, product in enumerate(cfg.DOC.product_list):
            if product.amount < 1: 
                continue
            if product.product_id: 
                product.product_id = f"{product.product_id}-{cfg.DOC.doc_id}"
            sum = sum + product.amount * product.price
            product_table.add_row([
                i+1, 
                product.product, 
                product.product_id, 
                product.variation, 
                product.amount, 
                f"{product.price:.2f}", 
                f"{product.amount * product.price:.2f}"])
            product_table.add_hline()

        product_table.add_hline()
        product_table.add_row([MultiColumn(5, align="l", data=""), bold("Summe"), bold(f"{sum:.2f}")])
### Total List
    latex.append(Command("hfill"))
    with latex.create(Tabular(table_spec="rl")) as total_table:
        total_table.add_row([bold("Kostenvoranschlag / Anzahlung"), bold(f"{sum:.2f} €")])
        if not cfg.DOC.q_fixed_price:
            total_table.add_row(["Kostendach", f"{cfg.DOC.q_price_cap:.2f} €"])
        total_table.add_row(["Bearbeitungszeit", cfg.DOC.q_lead_time])
### TERMS AND CONDITIONS ###
    if cfg.DOC.q_fixed_price:
        latex.append(NoEscape("\nDer Kostenvoranschlag versteht sich als Festpreis und entspricht dem finalen Rechnungsbetrag."))
    else:
        latex.append(NoEscape(f"\nDer Kostenvoranschlag von {sum:.2f} € versteht sich als eine " + bold("Prognose") + ". Der finale Rechnungsbetrag kann höher oder niedriger ausfallen. Eine eventuelle Differenz zwischen dem Rechnungsbetrag und der geleisteten Anzahlung wird mit der Rechnung ausgeglichen bzw erstattet. Sobald die Fertigungskosten das " + bold(f"Kostendach von {cfg.DOC.q_price_cap:.2f} € erreichen") + ", wird die Fertigung eingestellt und der bis dahin erreichte Arbeitsstand übergeben."))
###
    latex.append(NoEscape(f"\nDieses Angebot ist unverbindlich und 14 Tage gültig. Mit dem Zahlungseingang der Anzahlung in Höhe des Kostenvoranschlags kommt eine " + bold("verbindliche Bestellung") + f" zustande.\n\nBitte überweisen Sie hierfür die Anzahlung von {sum:.2f} € auf eines der folgenden Konten und geben Sie dabei die " + bold(f"Angebot Nr. {cfg.DOC.doc_id}") + " als Verwendungszweck an:"))
### PAYMENT METHODS ###
    latex.append(Command("vspace", "1.5em"))
    latex.append(Command("newline"))

    if cfg.DOC.payment_method.paypal:
        latex.append(Command("noindent"))
        with latex.create(MiniPage(width=r"\textwidth")):
            latex.append(bold("Paypal", escape=False))
            latex.append("\n@ACME\nhttps://www.paypal.me/acme")
        latex.append(Command("vspace", "1.5em"))
        latex.append(Command("newline"))

    if cfg.DOC.payment_method.bank:
        latex.append(Command("noindent"))
        with latex.create(MiniPage(width=r"\textwidth")):
            latex.append(bold("Zentralbank", escape=False))
            latex.append("\nKontoinhaber: Max Geschäftsmann\nIBAN: DE01 1111 2222 3333 4444 55\nBIC: ABCHEFG1HIJ")
        latex.append(Command("vspace", "1.5em"))
        latex.append(Command("newline"))

    if cfg.DOC.payment_method.revolut:
        latex.append(Command("noindent"))
        with latex.create(MiniPage(width=r"\textwidth")):
            latex.append(bold("Revolut", escape=False))
            latex.append("\n@ACME\nhttps://www.revolut.me/acme")
        latex.append(Command("vspace", "1.5em"))
        latex.append(Command("newline"))
###
    latex.append(NoEscape("\nEin Widerrufsrecht besteht nicht, da die von mir angebotenen Produkte ausschließlich nach Kundenspezifikation angefertigt und eindeutig auf die persönlichen Bedürfnisse zugeschnitten sind."))
###
    latex.append(Command("closing", f"Mit freundlichen Grüßen\n{cfg.S_NAME}"))
    latex.append(Command("ps", "Als Kleinunternehmer im Sinne von § 19 Abs. 1 UStG wird keine Umsatzsteuer berechnet."))
    latex.append(Command("end", "letter"))
###
    print("Building LaTeX...")
    latex.generate_tex()
    latex.generate_pdf(clean_tex=False)