# Copyright (c) 2026, parth and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Airplane(Document):
    def validate(self):
        self.check_airplane_capacity()


def check_airplane_capacity(self):
    flight = frappe.get_doc("Airplane Flight", self.flight)

    airplane = frappe.get_doc("Airplane", flight.airplane)

    ticket_count = frappe.db.count("Airplane Ticket",{"flight":self.flight})

    if ticket_count >= airplane.capacity:
        frappe.throw("Airplane capacity exceed for this flight")