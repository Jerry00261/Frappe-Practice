import frappe
import time


def process_contact_request(request_name):

    print(f"Started processing {request_name}", flush=True)

    time.sleep(5)

    print(f"Finished processing {request_name}", flush=True)


def count_open_requests():

    count = frappe.db.count(
        "Contact Request",
        {"status": "Open"}
    )

    print(f"There are currently {count} open requests.", flush=True)