# Copyright (c) 2026, Your name and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ContactRequest(Document):

	def validate(self):

		if len(self.message.strip()) < 10:

			return frappe.throw("Message must contain at least 10 characters.")
		
	def before_insert(self):
	
			self.status = "Open"
	
	