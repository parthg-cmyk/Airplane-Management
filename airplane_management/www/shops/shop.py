import frappe

def get_context(context):

    shop = frappe.get_doc(
        "Airport Shop",
        frappe.form_dict.shop
    )

    context.shop = shop