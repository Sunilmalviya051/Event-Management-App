# Copyright (c) 2025, BWH and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Ticket(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		event: DF.Link
		full_name: DF.Data
		name: DF.Int | None
		qr_code: DF.AttachImage | None
		registration: DF.Link | None
	# end: auto-generated types

	def after_insert(self):
		self.generate_qr_code()

	def generate_qr_code(self):
		import qrcode
		import io

		img = qrcode.make(f"{self.name}")
		output = io.BytesIO()
		img.save(output, format="PNG")
		hex_data = output.getvalue()

		# push to s3

		file = frappe.get_doc({
			"doctype": "File",
			"file_name": f"qr-code-{self.name}.png",
			"content": hex_data,
			"attached_to_doctype": "Ticket",
			"attached_to_name": self.name,
			"attached_to_field": "qr_code"
		}).save()

		self.qr_code = file.file_url
		self.save()
