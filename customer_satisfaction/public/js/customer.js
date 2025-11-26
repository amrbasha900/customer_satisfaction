// Add this to customer_satisfaction/customer_satisfaction/doctype/customer/customer.js
// Or create as a Client Script in ERPNext

frappe.ui.form.on('Customer', {
    refresh: function(frm) {
        // Add custom buttons for satisfaction survey
        if (!frm.is_new()) {
            // Generate Link Button
            frm.add_custom_button(__('Generate Satisfaction Link'), function() {
                frappe.prompt([
                    {
                        label: 'Company',
                        fieldname: 'company',
                        fieldtype: 'Link',
                        options: 'Company',
                        reqd: 1,
                        default: frappe.defaults.get_user_default('Company')
                    }
                ],
                function(values) {
                    frappe.call({
                        method: 'customer_satisfaction.utils.generate_and_save_link',
                        args: {
                            customer_name: frm.doc.name,
                            company: values.company
                        },
                        callback: function(r) {
                            if (r.message) {
                                frm.reload_doc();
                                
                                // Show link in dialog
                                frappe.msgprint({
                                    title: __('Survey Link Generated'),
                                    indicator: 'green',
                                    message: `
                                        <div style="margin: 20px 0;">
                                            <p><strong>Survey Link:</strong></p>
                                            <input type="text" 
                                                   class="form-control" 
                                                   value="${r.message}" 
                                                   readonly 
                                                   onclick="this.select()">
                                            <button class="btn btn-primary btn-sm mt-2" 
                                                    onclick="navigator.clipboard.writeText('${r.message}'); frappe.show_alert('Copied to clipboard!')">
                                                <i class="fa fa-copy"></i> Copy Link
                                            </button>
                                        </div>
                                    `
                                });
                            }
                        }
                    });
                },
                __('Select Company'),
                __('Generate')
                );
            }, __('Satisfaction Survey'));
            
            // Send Email Button
            if (frm.doc.email_id) {
                frm.add_custom_button(__('Send Survey Email'), function() {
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
                            label: 'Email',
                            fieldname: 'email',
                            fieldtype: 'Data',
                            reqd: 1,
                            default: frm.doc.email_id,
                            read_only: 1
                        },
                        {
                            label: 'Subject',
                            fieldname: 'subject',
                            fieldtype: 'Data',
                            reqd: 1,
                            default: __('We Value Your Feedback - Customer Satisfaction Survey')
                        },
                        {
                            label: 'Custom Message (Optional)',
                            fieldname: 'custom_message',
                            fieldtype: 'Small Text',
                            description: __('Add a personal message to the email')
                        }
                    ],
                    function(values) {
                        frappe.call({
                            method: 'customer_satisfaction.utils.send_satisfaction_email',
                            args: {
                                customer_name: frm.doc.name,
                                company: values.company,
                                email: values.email,
                                subject: values.subject,
                                custom_message: values.custom_message
                            },
                            callback: function(r) {
                                if (r.message) {
                                    frappe.show_alert({
                                        message: __('Survey email sent successfully to ') + values.email,
                                        indicator: 'green'
                                    });
                                }
                            }
                        });
                    },
                    __('Send Survey Email'),
                    __('Send')
                    );
                }, __('Satisfaction Survey'));
            }
            
            // View Satisfaction History Button
            frm.add_custom_button(__('View Satisfaction History'), function() {
                frappe.route_options = {
                    'customer': frm.doc.name
                };
                frappe.set_route('List', 'Local Customer Satisfaction');
            }, __('Satisfaction Survey'));
        }
    }
});