from modules.google_sheet import SeptaSheet

def main():
    sheet = SeptaSheet()

    print("Before deletion...")
    sheet.delete_removed_requisitions()
    print("Finished.")

if __name__ == "__main__":
    main()