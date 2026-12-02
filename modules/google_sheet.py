import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime

SCOPES = [
    "https://spreadsheets.google.com/feeds",
    "https://www.googleapis.com/auth/drive"
]

SERVICE_ACCOUNT_FILE = r"C:\SEPTA AUTODOWNLOAD\credentials.json"
SPREADSHEET_NAME = "Requisitions"
WORKSHEET_NAME = "Daily Requisitions"

class SeptaSheet:

    def __init__(self):
        creds = ServiceAccountCredentials.from_json_keyfile_name(
            SERVICE_ACCOUNT_FILE,
            SCOPES
        )

        client = gspread.authorize(creds)

        self.ws = (
            client
            .open(SPREADSHEET_NAME)
            .worksheet(WORKSHEET_NAME)
        )

    def append_rows(self, rows):

        if not rows:
            return

        self.ws.append_rows(
            rows,
            value_input_option="USER_ENTERED",
            table_range="A:N"
        )

    def find_requisition_rows(self, requisition_no, open_date):

        matches = []

        open_date = normalize_date(open_date)

        print(f"\nSearching for: {requisition_no}")
        print(f"Open date from scraper: {open_date}")

        cells = self.ws.findall(requisition_no)

        print(f"findall() returned {len(cells)} match(es)")

        for cell in cells:

            sheet_open = normalize_date(
                self.ws.cell(cell.row, 3).value
            )

            print(
                f"Row {cell.row} | "
                f"Sheet Open Date: {sheet_open}"
            )

            if sheet_open == open_date:
                print(">>> MATCH FOUND")
                matches.append(cell)

        return matches
    def delete_removed_requisitions(self):

        today = datetime.now().strftime("%m/%d/%Y")

        data = self.ws.get_all_values()

        if len(data) <= 1:
            return

        header = data[:1]
        rows = data[1:]

        kept_rows = []

        for row in rows:

            if len(row) > 0 and row[0] == today:
                kept_rows.append(row)

        # Clear only the data rows (leave the header)
        self.ws.batch_clear([f"A2:N{len(data)}"])

        if kept_rows:
            self.ws.update(
                f"A2:N{len(kept_rows)+1}",
                kept_rows,
                value_input_option="USER_ENTERED"
            )

    def update_requisition(self, requisition_no, open_date, rows):

        cell = None

        open_date = normalize_date(open_date)

        for c in self.ws.findall(requisition_no):

            sheet_open = normalize_date(
                self.ws.cell(c.row, 3).value
            )

            if sheet_open == open_date:
                cell = c
                break

        if cell is None:
            return False

        start_row = cell.row

        changed = False
        
        today = datetime.now().strftime("%m/%d/%Y")

        for i, new_row in enumerate(rows):

            row_num = start_row + i

            # Existing values from columns C:N
            existing = self.ws.row_values(row_num)[2:14]

            # New values for columns C:N
            new_values = [str(v) if v is not None else "" for v in new_row[2:14]]

            normalized_existing = existing.copy()
            normalized_new = new_values.copy()

            # Normalize date columns
            normalized_existing[0] = normalize_date(normalized_existing[0])
            normalized_new[0] = normalize_date(normalized_new[0])

            normalized_existing[1] = normalize_date(normalized_existing[1])
            normalized_new[1] = normalize_date(normalized_new[1])

            normalized_existing[11] = normalize_date(normalized_existing[11])
            normalized_new[11] = normalize_date(normalized_new[11])

            # Normalize Close Time (Column E within C:N)
            def normalize_time(t):
                t = str(t).strip()

                try:
                    return datetime.strptime(t, "%I:%M %p").strftime("%H:%M")
                except:
                    try:
                        return datetime.strptime(t, "%H:%M").strftime("%H:%M")
                    except:
                        return t

            def normalize_number(v):
                try:
                    n = float(str(v).strip())
                    if n.is_integer():
                        return str(int(n))
                    return str(n)
                except:
                    return str(v).strip()

            normalized_existing[2] = normalize_time(normalized_existing[2])
            normalized_new[2] = normalize_time(normalized_new[2])

            normalized_existing[7] = normalize_number(normalized_existing[7])
            normalized_new[7] = normalize_number(normalized_new[7])

            # Normalize Stock Number (last-but-one column within C:N)
            normalized_existing[10] = normalized_existing[10].lstrip("0")
            normalized_new[10] = normalized_new[10].lstrip("0")

            #print(f"\nComparing Row {row_num}")

            for col, (old, new) in enumerate(zip(normalized_existing, normalized_new), start=3):

                if old != new:
                    print(f"\nRow {row_num}")
                    print(f"Column {col} differs")
                    print(f"Old : {repr(old)}")
                    print(f"New : {repr(new)}")
 
            if normalized_existing != normalized_new:

                self.ws.update(
                    f"A{row_num}:N{row_num}",
                    [[today, "Updated"] + new_row[2:14]],
                    value_input_option="USER_ENTERED"
                )

                changed = True

            else:

                self.ws.update(
                    f"A{row_num}:B{row_num}",
                    [[today, "Unchanged"]],
                    value_input_option="USER_ENTERED"
                )

        return changed

def normalize_date(date_str):

    if not date_str:
        return ""

    try:
        date_str = str(date_str).strip().replace("-", "/")

        return datetime.strptime(
            date_str,
            "%m/%d/%Y"
        ).strftime("%m/%d/%Y")

    except Exception:
        return str(date_str).strip()

def build_rows(
    today_date,
    status,
    open_date,
    close_date,
    close_time,
    requisition_no,
    commodity_code,
    line_df,
    attachment_count
):

    rows = []


    for _, line in line_df.iterrows():

        rows.append([
            today_date,
            status,
            normalize_date(open_date),
            normalize_date(close_date),
            close_time,
            requisition_no,
            line["Line #"],
            attachment_count,
            line["Description"],
            line["Quantity Needed"],
            line["Unit of Measure"],
            commodity_code,
            line["Stock Number"],
            normalize_date(line["Required Date"])
        ])

        #for i, row in enumerate(rows, start=1):
             #print(f"\nRow {i}")
             #print(f"Columns: {len(row)}")
             #print(row)

    return rows

