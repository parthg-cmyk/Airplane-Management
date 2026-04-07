import frappe

def get_context(context):

    name = frappe.form_dict.name

    context.flight = frappe.get_doc("Airplane Flight", name)