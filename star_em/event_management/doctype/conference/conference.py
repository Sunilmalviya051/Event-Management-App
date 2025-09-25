# Copyright (c) 2025, BWH and contributors
# For license information, please see license.txt

import frappe

from frappe.website.website_generator import WebsiteGenerator


class Conference(WebsiteGenerator):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from star_em.event_management.doctype.conference_talk.conference_talk import ConferenceTalk

		end_date: DF.Date | None
		is_published: DF.Check
		route: DF.Data | None
		start_date: DF.Date
		status: DF.Literal["Upcoming", "Ongoing", "Completed", "Cancelled"]
		talks: DF.Table[ConferenceTalk]
		ticket_price: DF.Currency
		title: DF.Data
	# end: auto-generated types

	@frappe.whitelist()
	def check_in(self, ticket_id: str):
		ci = frappe.new_doc("Event Check In")
		ci.event = self.name
		ci.ticket = ticket_id
		ci.save().submit()
