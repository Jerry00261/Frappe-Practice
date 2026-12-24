import frappe

def get_context(context):

    context.heading = "Welcome to Campus Hub!"

    meta = frappe.get_meta("Contact Request")
    topic_field = meta.get_field("topic")
    context.topics = (topic_field.options or "").splitlines()