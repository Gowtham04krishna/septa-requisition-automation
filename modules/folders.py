import os
from datetime import datetime
import shutil


def get_run_folder():
    """
    Downloads/YYYY/MM
    """

    today = datetime.now()

    year = today.strftime("%Y")
    month = today.strftime("%b").upper()

    folder = os.path.join(
        os.getcwd(),
        "Downloads",
        year,
        month
    )

    os.makedirs(folder, exist_ok=True)

    return folder

def get_requisition_folder(
    close_date,
    requisition_no,
    has_attachment,
):
    """
    Creates and returns the requisition folder.

    Updates are identified ONLY by requisition number.
    If a folder with the same requisition number exists,
    it is removed even if the close date has changed.
    """

    close_date = datetime.strptime(
        close_date,
        "%m/%d/%Y"
    ).strftime("%m-%d-%Y")

    run_folder = get_run_folder()

    attachment_folder = (
        "With Attachment"
        if has_attachment
        else "Without Attachment"
    )

    parent_folder = os.path.join(
        run_folder,
        attachment_folder
    )

    os.makedirs(parent_folder, exist_ok=True)

    # Delete any existing folder with this requisition number
    for existing_folder in os.listdir(parent_folder):
        existing_path = os.path.join(parent_folder, existing_folder)
        if (os.path.isdir(existing_path) and existing_folder.endswith(requisition_no)):
            shutil.rmtree(existing_path)

    folder = os.path.join(
        parent_folder,
        f"{close_date} - {requisition_no}"
    )

    os.makedirs(folder, exist_ok=True)

    return folder