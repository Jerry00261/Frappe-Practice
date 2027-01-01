import frappe

def contact_request_created(doc, method):

    frappe.enqueue(
        "campus_hub.tasks.process_contact_request",
        queue="short",
        request_name=doc.name,
        enqueue_after_commit=True
    )

    frappe.msgprint(f"Contact Request {doc.name} was created successfully!")

def contact_request_updated(doc, method):
    old_doc = doc.get_doc_before_save()
    if old_doc and old_doc.status != doc.status:
        frappe.msgprint(
            f"Status changed from {old_doc.status} to {doc.status}"
        )
def format_contact_request(doc, method):

    doc.full_name = doc.full_name.strip().title()
    doc.email = doc.email.strip().lower()

def prevent_open_request_deletion(doc, method):
    if doc.status != "Closed":
        frappe.throw("Cannot delete an open Contact Request. Please close it first.")

