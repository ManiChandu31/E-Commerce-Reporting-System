from create_database import create_database, create_mysql_jobs
from dynamic_insert import insert_excel_data
from dynamic_table import create_table_from_excel
from generate_report import generate_report
from send_email import send_customer_report_emails


def main():
    print("Starting E-Commerce Reporting Project...")

    create_database()
    create_table_from_excel()
    inserted_count = insert_excel_data()
    report_path = generate_report()
    create_mysql_jobs()

    print(f"Inserted rows: {inserted_count}")
    print(f"Report generated: {report_path}")

    sent_count = send_customer_report_emails(report_path)
    if sent_count:
        print(f"Customer emails sent successfully: {sent_count}")
    else:
        print("Email skipped. Add customer email addresses and SMTP credentials.")

    print("Project completed successfully.")


if __name__ == "__main__":
    main()
