import frappe

@frappe.whitelist()
def hello(full_name=None):
    if full_name:
        return f"Hello, {full_name}!"
    return "Hello from Campus Hub!"

@frappe.whitelist(methods=["POST"])
def create_contact_request(full_name, email, topic, message):
    doc = frappe.get_doc({
        "doctype": "Contact Request",
        "full_name": full_name,
        "email": email,
        "topic": topic,
        "message": message
    })

    doc.insert()

    return {
        "name": doc.name,
        "status": doc.status
    }