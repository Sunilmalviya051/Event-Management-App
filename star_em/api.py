import frappe
# import csv

@frappe.whitelist(allow_guest=True)
def get_information():
    frappe.db.count("Ticket", {"event": 1})
    return "ℹ️"
