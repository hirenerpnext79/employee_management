# Copyright (c) 2026, HNS and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

class HnsWebPageEmployee(Document):
	def validate(self):
		self.sync_enable_disable()

	def on_update(self):
		if not self.web_code:
			self.db_set('web_code', self.name)

	def sync_enable_disable(self):
		try:
			rows = self.hns_web_page_employee_details or []
			if not rows:
				return
			doc_before = self.get_doc_before_save()
			if doc_before and doc_before.enable_disable_all != self.enable_disable_all:
				val = 1 if self.enable_disable_all else 0
				for row in rows:
					row.enable_disable = val
			else:
				all_checked = all(bool(row.enable_disable) for row in rows)
				self.enable_disable_all = 1 if all_checked else 0
		except Exception as e:
			frappe.log_error(f"Error syncing enable_disable: {str(e)}", "sync_enable_disable")
