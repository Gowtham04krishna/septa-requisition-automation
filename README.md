 SEPTA Requisition Automation

A Python-based web automation system designed to streamline the extraction, tracking, and downloading of vendor requisitions from the SEPTA Vendor Portal.

The application automates requisition processing using Selenium, extracts detailed line-item information, downloads associated attachments, generates PDF copies, and maintains synchronized records in Google Sheets.

 Features

- **Automated Portal Login:** Securely accesses the SEPTA Vendor Portal using configured credentials.
- **Requisition Extraction:** Retrieves requisition details, including requisition numbers, opening dates, closing dates, closing times, and commodity codes.
- **Line Item Processing:** Extracts descriptions, quantities, units of measurement, stock numbers, and required dates.
- **Attachment Detection & Download:** Identifies and downloads attachments associated with individual requisition line items.
- **PDF Generation:** Automatically generates PDF copies of requisition details.
- **Google Sheets Integration:** Synchronizes extracted requisition data with Google Sheets.
- **Change Detection:** Identifies new, updated, and unchanged requisitions by comparing existing records.
- **Automated Folder Organization:** Organizes downloaded PDFs and attachments by year, month, requisition number, and attachment availability.
- **Daily Activity Logging:** Maintains execution logs and records newly discovered and updated requisitions.
- **Error Handling:** Handles individual requisition processing failures and attempts to recover without stopping the entire execution.

 Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Selenium | Browser automation |
| Pandas | Data extraction and processing |
| Google Sheets API | Data synchronization |
| gspread | Google Sheets integration |
| OAuth2 | Google service account authentication |
| PyMuPDF | PDF text extraction utilities |
| Chrome WebDriver | Browser automation |
| WebDriver Manager | ChromeDriver management |

 Project Structure

```text
septa-requisition-automation/
│
├── main.py
│
├── modules/
│   ├── attachments.py
│   ├── browser.py
│   ├── config_loader.py
│   ├── constants.py
│   ├── daily_log.py
│   ├── extractor.py
│   ├── folders.py
│   ├── google_sheet.py
│   ├── logger.py
│   ├── login.py
│   ├── navigation.py
│   ├── pagination.py
│   ├── pdf_extractor.py
│   ├── pdf_printer.py
│   ├── print_pdf.py
│   ├── requisition.py
│   └── requisition_list.py
│
├── config.ini
├── credentials.json
│
├── Downloads/
└── logs/
```

*Note: Keep configuration and credential files local. Do not commit sensitive files to GitHub.*

 Installation & Setup

 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/septa-requisition-automation.git

cd septa-requisition-automation
```

2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

 3. Install Dependencies

```bash
pip install selenium webdriver-manager pandas gspread oauth2client pymupdf lxml
```

 4. Configure Portal Credentials

Create a `config.ini` file in the project root.

```ini
[SEPTA]
BASE_URL = YOUR_PORTAL_LOGIN_URL
USERNAME = YOUR_USERNAME
PASSWORD = YOUR_PASSWORD
OUTPUT_FILE = output.xlsx
FOLDER_PATH = Downloads
```

Replace the placeholder values with your configuration.

5. Configure Google Sheets API

1. Create a Google Cloud project.
2. Enable Google Sheets API and Google Drive API.
3. Create a Google service account.
4. Download the service account JSON credentials.
5. Share your Google Spreadsheet with the service account email.
6. Configure the credential file path in the Google Sheets integration modules.

 Usage

Run the main application:

```bash
python main.py
```

The application will:

1. Launch Chrome.
2. Log in to the SEPTA Vendor Portal.
3. Navigate to the open requisitions list.
4. Process requisitions across available pages.
5. Extract requisition and line-item information.
6. Check for associated attachments.
7. Compare records against existing Google Sheets entries.
8. Add new requisitions or update existing records.
9. Generate PDF copies and download attachments.
10. Save daily activity logs and close the browser.

 📁 Output Organization

Downloaded files are automatically organized into a structured directory.

```text
Downloads/
│
└── 2026/
    └── DEC/
        ├── With Attachment/
        │   └── 12-15-2026 - REQUISITION_NUMBER/
        │       ├── REQUISITION_NUMBER.pdf
        │       └── attachment.pdf
        │
        └── Without Attachment/
            └── 12-20-2026 - REQUISITION_NUMBER/
                └── REQUISITION_NUMBER.pdf
```

Execution logs are maintained separately in the `logs/` directory.

 Google Sheets Integration

The application maintains two Google Sheets worksheets:

- **Daily Requisitions:** Stores extracted requisition and line-item information.
- **DAILY LOG:** Records newly discovered and updated requisitions for each execution.

It compares existing records with newly extracted information to identify changes.

 Security

- Never commit `config.ini` containing actual login credentials.
- Never upload Google service account credentials.
- Keep API keys and passwords outside version control.
- Use a `.gitignore` file to exclude sensitive configuration files and generated data.

 Requirements

- Python 3.9+
- Google Chrome
- SEPTA Vendor Portal access
- Google Cloud service account
- Google Sheets API and Google Drive API access

 Author

Developed using Python, Selenium, and Google Sheets API to automate vendor requisition processing and document management.
