import os
import base64
from datetime import datetime


def save_requisition_pdf(driver, logger, requisition_no, close_date, req_folder):
    """
    Save the currently opened requisition as a PDF.
    """

    os.makedirs(req_folder, exist_ok=True)

    # Convert date for Windows filename
    safe_close_date = datetime.strptime(
        close_date,
        "%m/%d/%Y"
    ).strftime("%m-%d-%Y")

    pdf_path = os.path.join(
        req_folder,
        f"{safe_close_date} - {requisition_no}.pdf"
    )

    result = driver.execute_cdp_cmd(
        "Page.printToPDF",
        {
            "printBackground": True,
            "preferCSSPageSize": True
        }
    )

    pdf_data = base64.b64decode(result["data"])

    with open(pdf_path, "wb") as f:
        f.write(pdf_data)

    return pdf_path