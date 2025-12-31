app_name = "suuqyo_design"
app_title = "Suuqyo Design"
app_publisher = "Madal suuqyo"
app_description = "Suuqyo design"
app_email = "suuqyo@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "suuqyo_design",
# 		"logo": "/assets/suuqyo_design/logo.png",
# 		"title": "Suuqyo Design",
# 		"route": "/suuqyo_design",
# 		"has_permission": "suuqyo_design.api.permission.has_app_permission"
# 	}
# ]

app_include_css = [
     "/assets/suuqyo_design/css/header.css", 
      "/assets/suuqyo_design/css/workspace.css", 
    
    # FontAwesome
    '/assets/suuqyo_design/js/lib/fontawesome/css/all.min.css'
]
    
app_include_js = [
    "/assets/suuqyo_design/js/suuqyo_design.js" , 

]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/suuqyo_design/css/suuqyo_design.css"
# app_include_js = "/assets/suuqyo_design/js/suuqyo_design.js"

# include js, css files in header of web template
# web_include_css = "/assets/suuqyo_design/css/suuqyo_design.css"
# web_include_js = "/assets/suuqyo_design/js/suuqyo_design.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "suuqyo_design/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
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
# app_include_icons = "suuqyo_design/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "suuqyo_design.utils.jinja_methods",
# 	"filters": "suuqyo_design.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "suuqyo_design.install.before_install"
# after_install = "suuqyo_design.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "suuqyo_design.uninstall.before_uninstall"
# after_uninstall = "suuqyo_design.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "suuqyo_design.utils.before_app_install"
# after_app_install = "suuqyo_design.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "suuqyo_design.utils.before_app_uninstall"
# after_app_uninstall = "suuqyo_design.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "suuqyo_design.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"suuqyo_design.tasks.all"
# 	],
# 	"daily": [
# 		"suuqyo_design.tasks.daily"
# 	],
# 	"hourly": [
# 		"suuqyo_design.tasks.hourly"
# 	],
# 	"weekly": [
# 		"suuqyo_design.tasks.weekly"
# 	],
# 	"monthly": [
# 		"suuqyo_design.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "suuqyo_design.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "suuqyo_design.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "suuqyo_design.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["suuqyo_design.utils.before_request"]
# after_request = ["suuqyo_design.utils.after_request"]

# Job Events
# ----------
# before_job = ["suuqyo_design.utils.before_job"]
# after_job = ["suuqyo_design.utils.after_job"]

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
# 	"suuqyo_design.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

fixtures = [
    {
        "doctype": "Home Page",
    },
]