// Customer List View Script for Bulk Survey Email

frappe.listview_settings['Customer'] = {
    onload: function(listview) {
        // Add bulk action for sending survey emails
        listview.page.add_actions_menu_item(__('Send Survey Emails'), function() {
            let selected_docs = listview.get_checked_items();
            
            if (selected_docs.length === 0) {
                frappe.msgprint(__('Please select customers to send survey emails'));
                return;
            }
            
            // Show loading message
            frappe.show_alert({
                message: __('Fetching customer details...'),
                indicator: 'blue'
            });
            
            // Fetch full customer details including email_id
            frappe.call({
                method: 'frappe.client.get_list',
                args: {
                    doctype: 'Customer',
                    filters: [['name', 'in', selected_docs.map(d => d.name)]],
                    fields: ['name', 'customer_name', 'email_id', 'territory']
                },
                callback: function(r) {
                    if (!r.message) {
                        frappe.msgprint(__('Error fetching customer details'));
                        return;
                    }
                    
                    let customers = r.message;
                    
                    // Filter customers with email addresses
                    let customers_with_email = customers.filter(doc => doc.email_id);
                    let customers_without_email = customers.filter(doc => !doc.email_id);
                    
                    if (customers_with_email.length === 0) {
                        frappe.msgprint(__('None of the selected customers have email addresses'));
                        return;
                    }
                    
                    // Show warning for customers without email
                    let warning_message = '';
                    if (customers_without_email.length > 0) {
                        warning_message = `<div class="alert alert-warning">
                            <strong>Warning:</strong> ${customers_without_email.length} customer(s) will be skipped as they don't have email addresses:
                            <ul>${customers_without_email.map(c => `<li>${c.name} - ${c.customer_name}</li>`).join('')}</ul>
                        </div>`;
                    }
                    
                    // Show confirmation dialog
                    frappe.prompt([
                {
                    label: 'Company',
                    fieldname: 'company',
                    fieldtype: 'Link',
                    options: 'Company',
                    reqd: 1,
                    default: frappe.defaults.get_user_default('Company')
                },
                {
                    label: 'Email Subject',
                    fieldname: 'subject',
                    fieldtype: 'Data',
                    reqd: 1,
                    default: __('We Value Your Feedback - Customer Satisfaction Survey')
                },
                {
                    label: 'Custom Message (Optional)',
                    fieldname: 'custom_message',
                    fieldtype: 'Small Text',
                    description: __('Add a personal message to all emails')
                },
                {
                    label: 'Preview',
                    fieldname: 'preview',
                    fieldtype: 'HTML',
                    options: `
                        ${warning_message}
                        <div class="alert alert-info">
                            <strong>Ready to send:</strong> ${customers_with_email.length} customer(s) will receive survey emails:
                            <ul>${customers_with_email.map(c => `<li>${c.name} - ${c.customer_name} (${c.email_id})</li>`).join('')}</ul>
                        </div>
                    `
                }
            ],
            function(values) {
                // Send bulk emails
                frappe.call({
                    method: 'customer_satisfaction.utils.send_bulk_satisfaction_emails',
                    args: {
                        customers: customers_with_email.map(c => c.name),
                        company: values.company,
                        subject: values.subject,
                        custom_message: values.custom_message
                    },
                    callback: function(r) {
                        if (r.message) {
                            frappe.show_alert({
                                message: __('Survey emails sent to ') + r.message.success_count + __(' customers'),
                                indicator: 'green'
                            });
                            
                            if (r.message.failed_count > 0) {
                                frappe.msgprint({
                                    title: __('Partial Success'),
                                    message: `${r.message.success_count} emails sent successfully. ${r.message.failed_count} failed.`,
                                    indicator: 'orange'
                                });
                            }
                        }
                    }
                });
            },
                    __('Send Bulk Survey Emails'),
                    __('Send to All')
                    );
                }
            });
        });
    }
};
