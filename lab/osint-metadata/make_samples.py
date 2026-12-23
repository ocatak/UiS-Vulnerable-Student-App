#!/usr/bin/env python3
"""make_samples.py -- generate lab documents that leak metadata (Chapter 3, OSINT).

Builds two office documents whose *metadata* carries information a careless
publisher never meant to ship: a real author name, a service account, internal
UNC paths, and exact software versions. Every value here is FICTIONAL -- the
company "Nordhavn Logistics AS" and the people do not exist. The point is to
give you a safe, reproducible target for `exiftool` / `pdfinfo` / `mdls` so you
can see what real public documents routinely expose.

    pip install reportlab pypdf python-docx
    python3 make_samples.py
    exiftool samples/quarterly-report.pdf samples/staff-memo.docx

Local-only. Nothing here touches the network or any real person's data.
"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "samples")
os.makedirs(OUT, exist_ok=True)

# Fictional, deliberately "leaky" metadata -------------------------------------
AUTHOR      = "Jon Vold"                 # a real name -> phishing target / user enum
SERVICE_ACC = "svc-reports"             # a service account -> AD naming convention
COMPANY     = "Nordhavn Logistics AS"   # org (fictional)
INTERNAL    = r"\\fileserver01\finance\templates\quarterly.dotx"  # internal path
WORD_VER    = "Microsoft Office Word 16.0 (Microsoft 365)"        # software/patch level


def make_pdf():
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4
    from pypdf import PdfReader, PdfWriter

    tmp = os.path.join(OUT, "_body.pdf")
    c = canvas.Canvas(tmp, pagesize=A4)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(72, 760, "Nordhavn Logistics AS")
    c.setFont("Helvetica", 11)
    c.drawString(72, 735, "Q3 Internal Review -- DRAFT, not for distribution.")
    c.drawString(72, 715, "(The interesting part of this file is its metadata, not its body.)")
    c.showPage()
    c.save()

    reader = PdfReader(tmp)
    writer = PdfWriter()
    for p in reader.pages:
        writer.add_page(p)
    writer.add_metadata({
        "/Title": "Q3 Internal Review (DRAFT)",
        "/Author": AUTHOR,
        "/Subject": "Quarterly financials -- internal only",
        "/Keywords": f"internal; draft; template={INTERNAL}",
        "/Creator": WORD_VER,
        "/Producer": WORD_VER,
    })
    dst = os.path.join(OUT, "quarterly-report.pdf")
    with open(dst, "wb") as fh:
        writer.write(fh)
    os.remove(tmp)
    print("wrote", os.path.relpath(dst, HERE))


def make_docx():
    from docx import Document

    doc = Document()
    doc.add_heading("Nordhavn Logistics AS", level=1)
    doc.add_paragraph("Staff reorganisation memo -- internal. "
                      "The body is dull on purpose; read the core properties.")
    cp = doc.core_properties
    cp.author = AUTHOR                 # "Creator" in the Office core properties
    cp.last_modified_by = SERVICE_ACC  # who last saved it -> a service account
    cp.title = "Staff Reorg Memo"
    cp.category = COMPANY
    cp.comments = f"Generated from {INTERNAL}"
    cp.revision = 7
    dst = os.path.join(OUT, "staff-memo.docx")
    doc.save(dst)
    print("wrote", os.path.relpath(dst, HERE))


if __name__ == "__main__":
    make_pdf()
    make_docx()
    print("done -- now run:  exiftool samples/*  (or pdfinfo / mdls)")
