# OSINT lab — metadata in public documents (Chapter 3, §3.1b)

Public documents leak **metadata**: author and "last saved by" names, the software and version that
made them, internal file paths, and sometimes GPS coordinates — none of it visible on the page, all
of it shipped with the file. This lab gives you a safe, reproducible target so you can see it with
`exiftool`.

Everything here is **fictional** — the company *Nordhavn Logistics AS* and the people do not exist —
and **local-only**: nothing touches the network or any real person's data. As always, only extract
metadata from documents you own or are explicitly authorised to assess.

## Run it

```bash
pip install reportlab pypdf python-docx     # one-time, to build the samples
python3 make_samples.py                     # writes samples/quarterly-report.pdf and staff-memo.docx
exiftool samples/*                          # read the metadata (brew install exiftool / apt install libimage-exiftool-perl)
```

No `exiftool`? `pdfinfo samples/quarterly-report.pdf` and
`unzip -p samples/staff-memo.docx docProps/core.xml` show the same fields.

## What leaks, and why it matters

| Field | Sample value | What an attacker gets |
|-------|--------------|------------------------|
| Author / Creator | `Jon Vold` | a real name → phishing target, email/username scheme (Ch 15) |
| Last Modified By | `svc-reports` | a service account → Active Directory naming convention |
| Keywords / path | `\\fileserver01\finance\templates\…` | an internal file server and share name |
| Creator / Producer | `Microsoft Office Word 16.0 …` | software + version → patch level, parser CVEs |
| (photos) GPS | — | where the photo was taken |

At scale, `metagoofil` and **FOCA** harvest every public document under a domain (via a
`site:example.com filetype:docx` dork) and bulk-extract this — authorised scope only.

## The fix (defender's view, §3.8)

Strip metadata before publishing:

```bash
exiftool -all= file.pdf        # clears all metadata (keeps a _original backup unless -overwrite_original)
```

In Office: **File → Info → Check for Issues → Inspect Document → Remove**. Mature organisations
sanitise documents automatically at the egress. Run `exiftool` on something your own organisation has
already published — you will usually find something.

## Files

- `make_samples.py` — builds the two leaky sample documents (idempotent; safe to re-run).
- `samples/` — the generated PDF and DOCX (regenerate anytime with the script).
