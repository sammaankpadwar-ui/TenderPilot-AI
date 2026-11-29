
import pymupdf
import re

def analyze_tender(pdf_file):

    doc = pymupdf.open(stream=pdf_file.read(), filetype="pdf")

    text = "\n".join(page.get_text() for page in doc)
    total_pages = len(doc)
    doc.close()

    clean = re.sub(r'\s+', ' ', text)

    # EMD: extract only the value beside the EMD Amount label
    emd_match = re.search(
        r'EMD\s+Amount\s+in\s*[₹]?\s*([0-9][0-9,]*)',
        clean,
        re.IGNORECASE
    )
    emd = emd_match.group(1) if emd_match else "Not found"

    # Date formats: 07-Dec-2026, 7 December 2026, 07/12/2026
    date_pattern = (
        r'\b\d{1,2}[-/\s]+'
        r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec'
        r'|January|February|March|April|June|July|August|'
        r'September|October|November|December|\d{1,2})'
        r'[-/\s]+\d{2,4}\b'
    )

    # Search dates only near relevant deadline labels
    deadline_labels = [
        "Bid Submission End Date",
        "Bid Submission Closing Date",
        "Submission End Date",
        "Last Date for Submission",
        "Closing Date",
        "Tender Closing Date"
    ]

    deadlines = []

    for label in deadline_labels:
        for match in re.finditer(re.escape(label), clean, re.IGNORECASE):
            nearby = clean[match.end():match.end() + 250]
            found = re.findall(date_pattern, nearby, re.IGNORECASE)
            deadlines.extend(found)

    # Detect tender category using the tender's actual description
    title_match = re.search(
        r'Work /Item\(s\) Title\s+(.*?)\s+Work Description',
        clean,
        re.IGNORECASE
    )

    title = title_match.group(1).strip() if title_match else "Not found"

    if re.search(r'\bGoods\b', clean, re.IGNORECASE) and re.search(
        r'\b(supply|equipment|installation)\b', title, re.IGNORECASE
    ):
        category = "Goods / Equipment Supply"
    elif re.search(r'\b(civil construction|road construction|building construction)\b',
                   title, re.IGNORECASE):
        category = "Civil Construction"
    elif re.search(r'\b(electrical line|transformer installation|substation construction)\b',
                   title, re.IGNORECASE):
        category = "Electrical Infrastructure"
    elif re.search(r'\b(railway track|railway construction)\b',
                   title, re.IGNORECASE):
        category = "Railway Work"
    else:
        category = "Needs Manual Review"

    return {
        "total_pages": total_pages,
        "tender_title": title,
        "emd_amount": emd,
        "submission_deadline_candidates": list(dict.fromkeys(deadlines)),
        "category": category,
        "text": text
    }

print("TenderPilot AI Analyzer updated successfully!")
