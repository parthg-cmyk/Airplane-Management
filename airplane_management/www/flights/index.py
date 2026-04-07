import frappe

def get_context(context):
    context.flights = frappe.get_all(
        "Airplane Flight",
        fields=["name","airplane","source_airport_code","destination_airport_code","date_of_departure"]
    )