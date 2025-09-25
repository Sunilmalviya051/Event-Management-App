# Copyright (c) 2025, BWH and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ConferenceRegistration(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from star_em.event_management.doctype.event_attendee.event_attendee import EventAttendee

		amended_from: DF.Link | None
		attendees: DF.Table[EventAttendee]
		event: DF.Link
		is_paid: DF.Check
		total_amount: DF.Currency
	# end: auto-generated types

	def before_save(self):
		price = frappe.db.get_value("Conference", self.event, "ticket_price")
		self.total_amount = len(self.attendees) * price

	def before_submit(self):
		if not self.is_paid:
			frappe.throw("Can't submit unpaid registration!")

	def on_submit(self):
		# generate tickets
		for a in self.attendees:
			t = frappe.new_doc("Ticket")
			t.event = self.event
			t.full_name = a.full_name
			t.registration = self.name
			t.save()

	def on_cancel(self):
		frappe.db.delete("Ticket", {"registration": self.name})
