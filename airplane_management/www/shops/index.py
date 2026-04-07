import frappe

def get_context(context):

    context.shops = frappe.get_all(
        "Airport Shop",
        filters={"status": "Available"},
        fields=[
            "name",
            "shop_name",
            "shop_number",
            "airport",
            "area"
        ]
    )