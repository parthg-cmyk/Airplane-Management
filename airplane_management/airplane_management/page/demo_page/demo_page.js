frappe.pages['demo-page'].on_page_load = function(wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Demo Page',
		single_column: true
	});

	page.set_title("My Page");
	
	page.set_indicator('Done','green')

	let $btn = page.set_primary_action('New',()=>frappe.msgprint("Clicked New Button"))

	$(frappe.render_template("demo_page",{
		data : 'Hi Frappe!'
	})).appendTo(page.body);
}