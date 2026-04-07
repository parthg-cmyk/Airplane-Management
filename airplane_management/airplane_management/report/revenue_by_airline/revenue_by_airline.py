# Copyright (c) 2026, parth and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
		columns = [
			{
				"label": "Airplane",
				"fieldname": "airplane",
				"fieldtype": "Link",
				"options": "Airplane",
				"width": 200
			},
			{
				"label": "Revenue",
				"fieldname": "revenue",
				"fieldtype": "Currency",
				"width": 150
			}
		]

		data = []
		total_revenue = 0

		# get all airplanes
		airplanes = frappe.get_all("Airplane", fields=["name"])

		for airplane in airplanes:

			# get flights of airplane
			flights = frappe.get_all(
				"Airplane Flight",
				filters={"airplane": airplane.name},
				fields=["name"]
			)

			flight_names = [f.name for f in flights]

			revenue = 0

			if flight_names:
				tickets = frappe.get_all(
					"Airplane Ticket",
					filters={
						"flight": ["in", flight_names],
						"docstatus": 1
					},
					fields=["total_amount"]
				)

				revenue = sum(t.total_amount for t in tickets)

			total_revenue += revenue

			data.append({
				"airplane": airplane.name,
				"revenue": revenue
			})

		chart = {
			"data": {
				"labels": [d["airplane"] for d in data],
				"datasets": [
					{
						"name": "Revenue",
						"values": [d["revenue"] for d in data]
					}
				]
			},
			"type": "donut"
		}

		summary = [
			{
				"label": "Total Revenue",
				"value": total_revenue,
				"indicator": "Green"
			}
		]

		return columns, data, None, chart, summary