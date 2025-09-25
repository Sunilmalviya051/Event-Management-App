import frappe

def get_context(context):
    if "Event Manager" in frappe.get_roles():
        context.secret_message = "it works"
        context.is_manager = True
    else:
        pass
