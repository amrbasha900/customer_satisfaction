# Add this to your DocType (Customer or Company) as a custom button
# Or create a separate utility file

import frappe
import json
from urllib.parse import quote
from frappe.utils import get_url

@frappe.whitelist()
def generate_satisfaction_link(customer, company):
    """Generate a satisfaction survey link for a customer"""
    
    # Validate inputs
    if not frappe.db.exists('Customer', customer):
        frappe.throw("Invalid Customer")
    
    if not frappe.db.exists('Company', company):
        frappe.throw("Invalid Company")
    
    # Get customer details to include internal customer flag
    customer_doc = frappe.get_doc('Customer', customer)
    
    # Create token data
    token_data = {
        'customer': customer,
        'company': company,
        'is_internal_customer': customer_doc.is_internal_customer
    }
    
    # Encode token as URL-safe string
    token_str = json.dumps(token_data)
    token_bytes = frappe.safe_encode(token_str)
    token = quote(token_bytes.decode())
    
    # Generate URL
    base_url = get_url()
    survey_url = f"{base_url}/customer_satisfaction?token={token}"
    
    return survey_url


# Add Custom Field to Customer DocType to store the link
def create_custom_field():
    """Create custom field in Customer doctype to store satisfaction link"""
    
    if not frappe.db.exists('Custom Field', 'Customer-satisfaction_survey_link'):
        frappe.get_doc({
            'doctype': 'Custom Field',
            'dt': 'Customer',
            'label': 'Satisfaction Survey Link',
            'fieldname': 'satisfaction_survey_link',
            'fieldtype': 'Small Text',
            'insert_after': 'mobile_no',
            'read_only': 1,
            'description': 'Customer satisfaction survey link'
        }).insert(ignore_permissions=True)


# Add a button in Customer DocType to generate link
@frappe.whitelist()
def generate_and_save_link(customer_name, company):
    """Generate link and save it to customer record"""
    
    link = generate_satisfaction_link(customer_name, company)
    
    # Update customer record
    customer = frappe.get_doc('Customer', customer_name)
    customer.satisfaction_survey_link = link
    customer.save(ignore_permissions=True)
    
    frappe.msgprint(f"Survey link generated: {link}")
    
    return link


# Send email with satisfaction link
@frappe.whitelist()
def send_satisfaction_email(customer_name, company, email=None, subject=None, custom_message=None):
    """Send satisfaction survey email to customer"""
    
    customer = frappe.get_doc('Customer', customer_name)
    
    # Use provided email or customer's email
    recipient_email = email or customer.email_id
    if not recipient_email:
        frappe.throw("Customer email not found")
    
    # Generate link
    link = generate_satisfaction_link(customer_name, company)
    
    # Use provided subject or default
    email_subject = subject or "We Value Your Feedback - Customer Satisfaction Survey"
    
    # Add custom message if provided
    custom_msg_html = ""
    if custom_message:
        custom_msg_html = f"""
        <div style="background-color: #f8f9fa; padding: 15px; border-left: 4px solid #007bff; margin: 20px 0;">
            <p style="margin: 0; font-style: italic;">{custom_message}</p>
        </div>
        """
    
    # Email template
    message = f"""
    <div style="font-family: 'Cairo', Arial, sans-serif; max-width: 600px; margin: 0 auto; line-height: 1.6;">
        <div style="background: linear-gradient(135deg, #007bff 0%, #0056b3 100%); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0;">
            <h1 style="margin: 0; font-size: 24px;">Customer Satisfaction Survey</h1>
            <p style="margin: 10px 0 0 0; opacity: 0.9;">Your feedback matters to us</p>
        </div>
        
        <div style="background: white; padding: 30px; border-radius: 0 0 10px 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
            <h2 style="color: #333; margin-top: 0;">Dear {customer.customer_name},</h2>
            
            <p>We hope you're enjoying our products and services!</p>
            
            {custom_msg_html}
            
            <p>Your feedback is extremely important to us and helps us improve our services. 
            We would greatly appreciate it if you could take a few minutes to complete our 
            customer satisfaction survey.</p>
            
            <div style="text-align: center; margin: 30px 0;">
                <a href="{link}" 
                   style="background: linear-gradient(135deg, #28a745 0%, #20c997 100%); 
                          color: white; 
                          padding: 15px 30px; 
                          text-decoration: none; 
                          border-radius: 25px;
                          display: inline-block;
                          font-weight: bold;
                          font-size: 16px;
                          box-shadow: 0 4px 15px rgba(40, 167, 69, 0.3);
                          transition: all 0.3s ease;">
                    📝 Take Survey
                </a>
            </div>
            
            <p style="color: #666;">The survey will only take 5-10 minutes to complete.</p>
            
            <p>Thank you for being a valued customer!</p>
            
            <div style="margin-top: 40px; padding-top: 20px; border-top: 2px solid #f8f9fa;">
                <p style="margin: 0;">Best regards,<br>
                <strong style="color: #007bff;">{company}</strong></p>
            </div>
            
            <div style="margin-top: 30px; padding: 15px; background-color: #f8f9fa; border-radius: 5px;">
                <p style="color: #666; font-size: 12px; margin: 0;">
                    <strong>Alternative access:</strong> If the button doesn't work, copy and paste this link into your browser:<br>
                    <span style="word-break: break-all; color: #007bff;">{link}</span>
                </p>
            </div>
        </div>
    </div>
    """
    
    frappe.sendmail(
        recipients=[recipient_email],
        subject=email_subject,
        message=message,
        delayed=False
    )
    
    frappe.msgprint(f"Survey email sent to {recipient_email}")
    
    return True


# Send bulk emails with satisfaction links
@frappe.whitelist()
def send_bulk_satisfaction_emails(customers, company, subject=None, custom_message=None):
    """Send satisfaction survey emails to multiple customers"""
    
    if isinstance(customers, str):
        customers = json.loads(customers)
    
    success_count = 0
    failed_count = 0
    failed_customers = []
    
    email_subject = subject or "We Value Your Feedback - Customer Satisfaction Survey"
    
    for customer_name in customers:
        try:
            customer = frappe.get_doc('Customer', customer_name)
            
            if not customer.email_id:
                failed_count += 1
                failed_customers.append(f"{customer_name} (No email)")
                continue
            
            # Generate link for this customer
            link = generate_satisfaction_link(customer_name, company)
            
            # Add custom message if provided
            custom_msg_html = ""
            if custom_message:
                custom_msg_html = f"""
                <div style="background-color: #f8f9fa; padding: 15px; border-left: 4px solid #007bff; margin: 20px 0;">
                    <p style="margin: 0; font-style: italic;">{custom_message}</p>
                </div>
                """
            
            # Email template for bulk
            message = f"""
            <div style="font-family: 'Cairo', Arial, sans-serif; max-width: 600px; margin: 0 auto; line-height: 1.6;">
                <div style="background: linear-gradient(135deg, #007bff 0%, #0056b3 100%); color: white; padding: 30px; text-align: center; border-radius: 10px 10px 0 0;">
                    <h1 style="margin: 0; font-size: 24px;">Customer Satisfaction Survey</h1>
                    <p style="margin: 10px 0 0 0; opacity: 0.9;">Your feedback matters to us</p>
                </div>
                
                <div style="background: white; padding: 30px; border-radius: 0 0 10px 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1);">
                    <h2 style="color: #333; margin-top: 0;">Dear {customer.customer_name},</h2>
                    
                    <p>We hope you're enjoying our products and services!</p>
                    
                    {custom_msg_html}
                    
                    <p>Your feedback is extremely important to us and helps us improve our services. 
                    We would greatly appreciate it if you could take a few minutes to complete our 
                    customer satisfaction survey.</p>
                    
                    <div style="text-align: center; margin: 30px 0;">
                        <a href="{link}" 
                           style="background: linear-gradient(135deg, #28a745 0%, #20c997 100%); 
                                  color: white; 
                                  padding: 15px 30px; 
                                  text-decoration: none; 
                                  border-radius: 25px;
                                  display: inline-block;
                                  font-weight: bold;
                                  font-size: 16px;
                                  box-shadow: 0 4px 15px rgba(40, 167, 69, 0.3);">
                            📝 Take Survey
                        </a>
                    </div>
                    
                    <p style="color: #666;">The survey will only take 5-10 minutes to complete.</p>
                    
                    <p>Thank you for being a valued customer!</p>
                    
                    <div style="margin-top: 40px; padding-top: 20px; border-top: 2px solid #f8f9fa;">
                        <p style="margin: 0;">Best regards,<br>
                        <strong style="color: #007bff;">{company}</strong></p>
                    </div>
                    
                    <div style="margin-top: 30px; padding: 15px; background-color: #f8f9fa; border-radius: 5px;">
                        <p style="color: #666; font-size: 12px; margin: 0;">
                            <strong>Alternative access:</strong> If the button doesn't work, copy and paste this link into your browser:<br>
                            <span style="word-break: break-all; color: #007bff;">{link}</span>
                        </p>
                    </div>
                </div>
            </div>
            """
            
            frappe.sendmail(
                recipients=[customer.email_id],
                subject=email_subject,
                message=message,
                delayed=True  # Use delayed for bulk emails
            )
            
            success_count += 1
            
        except Exception as e:
            failed_count += 1
            failed_customers.append(f"{customer_name} ({str(e)})")
            frappe.log_error(f"Failed to send survey email to {customer_name}: {str(e)}")
    
    # Return summary
    result = {
        'success_count': success_count,
        'failed_count': failed_count,
        'failed_customers': failed_customers
    }
    
    if success_count > 0:
        frappe.msgprint(f"Survey emails queued for {success_count} customers")
    
    if failed_count > 0:
        frappe.msgprint(f"Failed to send emails to {failed_count} customers", indicator='red')
    
    return result