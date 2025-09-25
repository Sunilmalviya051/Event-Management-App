app_name = "star_em"
app_title = "StarEM"
app_publisher = "BWH"
app_description = "Event Managment App for Sep, 2025"
app_email = "buildwithhussain@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "star_em",
# 		"logo": "/assets/star_em/logo.png",
# 		"title": "StarEM",
# 		"route": "/star_em",
# 		"has_permission": "star_em.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# star_em/public/css/custom_css
# app_include_css = "/assets/star_em/css/custom.css"
# app_include_js = "/assets/star_em/js/star_em.js"

# include js, css files in header of web template
# web_include_css = "/assets/star_em/css/star_em.css"
# web_include_js = "/assets/star_em/js/star_em.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "star_em/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {
#     "Conference Registration": "public/js/doctype.js",
#     "Sales Invoice": "public/js/something.js"
# }
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "star_em/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
role_home_page = {
	"Event Manager": "events"
}

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "star_em.utils.jinja_methods",
# 	"filters": "star_em.utils.jinja_filters"
# }

# Installation
# ------------
# before_install = "star_em.install.before_install"
# after_install = "star_em.install.my_func"

# Uninstallation
# ------------

# before_uninstall = "star_em.uninstall.before_uninstall"
# after_uninstall = "star_em.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "star_em.utils.before_app_install"
# after_app_install = "star_em.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "star_em.utils.before_app_uninstall"
# after_app_uninstall = "star_em.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "star_em.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"ToDo": {
# 		"before_insert": "star_em.events.my_func"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"monthly": [
# 		"star_em.tasks.monthly",
#         "star_em.tasks.send_report"
# 	],
#     "Cron": {
#         "0 20 * * 3": "send_reminder"
# 	}
# }

# Testing
# -------

# before_tests = "star_em.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "star_em.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "star_em.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["star_em.utils.before_request"]
# after_request = ["star_em.utils.after_request"]

# Job Events
# ----------
# before_job = ["star_em.utils.before_job"]
# after_job = ["star_em.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"star_em.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

