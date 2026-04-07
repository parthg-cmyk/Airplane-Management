# Copyright (c) 2026, parth and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
import random
import string

class AirplaneTicket(Document):
	
    def validate(self):
        total_addons = 0

        for row in self.add_ons:
            total_addons += row.amount

        self.total_amount = self.flight_price + total_addons
        
    def before_submit(self):
        if self.status != "Boarded":
            frappe.throw("Passenger must be Boarded before submitting the ticket")
            
    def before_insert(self):
        number = random.randint(1,99)
        letter = random.choice(['A','B','C','D','E'])
        self.seat = f"{number}{letter}"
            
    
