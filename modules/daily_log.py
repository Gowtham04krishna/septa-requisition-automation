import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

SCOPES = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

SERVICE_ACCOUNT_FILE = r"C:\SEPTA AUTODOWNLOAD\credentials.json"

SPREADSHEET_NAME = "Requisitions"
WORKSHEET_NAME = "DAILY LOG"


class DailyLog:

    def __init__(self):

        creds = ServiceAccountCredentials.from_json_keyfile_name(
            SERVICE_ACCOUNT_FILE,
            SCOPES
        )

        client = gspread.authorize(creds)

        self.ws = client.open(
            SPREADSHEET_NAME
        ).worksheet(
            WORKSHEET_NAME
        )

    def save(self, new_list, updated_list):

        text = "__________ NEW __________\n"

        if new_list:
            text += "\n".join(new_list)
        else:
            text += "None"

        text += "\n\n__________ UPDATED __________\n"

        if updated_list:
            text += "\n".join(updated_list)
        else:
            text += "None"

        self.ws.append_row(
            [
                datetime.now().strftime("%Y-%m-%d"),
                text
            ],
            value_input_option="USER_ENTERED"
        )