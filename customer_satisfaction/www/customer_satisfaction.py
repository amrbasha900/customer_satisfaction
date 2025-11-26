import frappe
from frappe import _
import json

def get_context(context):
    """Get context for customer satisfaction form"""
    
    # Get parameters from URL
    token = frappe.form_dict.get('token')
    
    if not token:
        context.error = _("Invalid or missing token")
        return context
    
    try:
        # Decode token to get company and customer
        data = frappe.safe_decode(token)
        token_data = json.loads(data)
        
        company = token_data.get('company')
        customer = token_data.get('customer')
        
        # Validate company and customer exist
        if not frappe.db.exists('Company', company):
            context.error = _("Invalid company")
            return context
            
        if not frappe.db.exists('Customer', customer):
            context.error = _("Invalid customer")
            return context
        
        # Get customer details
        customer_doc = frappe.get_doc('Customer', customer)
        
        context.company = company
        context.customer = customer
        context.customer_name = customer_doc.customer_name
        context.territory = customer_doc.territory
        context.mobile_no = customer_doc.mobile_no
        context.is_internal_customer = customer_doc.is_internal_customer
        
        # Define rating questions based on 4 types: Naturetex, Internal, Export, Local
        if company == "Naturetex":
            # Naturetex customer questions (only these should show, all mandatory in DocType)
            context.rating_questions = [
                { 'field': 'sewing_quality_of_ready_made_garments', 'label': _('Sewing quality of ready made garments') },
                { 'field': 'sewing_quality_of_dolls', 'label': _('Sewing quality of dolls') },
                { 'field': 'quality_of_fabric__color', 'label': _('Quality of fabric / color') },
                { 'field': 'quality_of_packing', 'label': _('Quality of packing') },
                { 'field': 'quality_of_shipping_related_issues', 'label': _('Quality of shipping related issues') },
                { 'field': 'quality_of_certification_related_issues', 'label': _('Quality of certification related issues') },
                { 'field': 'offers', 'label': _('Offers') },
                { 'field': 'orders_confirmation', 'label': _('Orders confirmation') },
                { 'field': 'general_issue', 'label': _('General issue') },
                { 'field': 'regular_reports_weekly_monthly', 'label': _('Regular reports (weekly, monthly)') },
                { 'field': 'reliability_on_confirmed_delivery_times', 'label': _('Reliability on Confirmed Delivery Times') },
                { 'field': 'reliability_on_ordered_quantities', 'label': _('Reliability on Ordered Quantities') },
                { 'field': 'information_on_status_of_orders', 'label': _('Information on status of orders') },
                { 'field': 'documentation_of_deliveries', 'label': _('Documentation of deliveries') },
                { 'field': 'prices_and_competitiveness', 'label': _('Prices and Competitiveness') },
                { 'field': 'flexibility_about', 'label': _('Flexibility about') },
                { 'field': 'flexibility_patternlap_dipssamples', 'label': _('Flexibility (pattern,lap dips,samples)') },
                { 'field': 'lead_time_and_quality', 'label': _('Lead time and quality') }
            ]
        elif customer_doc.is_internal_customer:
            # Internal customer questions
            context.rating_questions = [
                { 'field': 'completion_of_documents_and_data_ent_with_the_goods', 'label': _('Completion of documents and data ent with the Goods') },
                { 'field': 'condition_and_quality_of_the_goods_and_packages_received', 'label': _('Condition and Quality of the Goods and Packages Received') },
                { 'field': 'timely_fulfillment_of_internal_requests', 'label': _('Timely fulfillment of internal requests') },
                { 'field': 'accessible_support_and_prompt_document_related_communication', 'label': _('Accessible support and prompt document related communication') },
                { 'field': 'quick_problem_resolution', 'label': _('Quick problem resolution') }
            ]
        elif getattr(customer_doc, 'customer_type', None) == 'Export':
            # Export customer questions
            context.rating_questions = [
                { 'field': 'quality_of_different_items', 'label': _('Quality of different items') },
                { 'field': 'diversity_of_products', 'label': _('Diversity of Products') },
                { 'field': 'quality_of_packaging', 'label': _('Quality of packaging') },
                { 'field': 'related_certification', 'label': _('Related certification') },
                { 'field': 'monthly_offers', 'label': _('Monthly Offers') },
                { 'field': 'flexibility_in_orders', 'label': _('Flexibility in orders') },
                { 'field': 'feedback_on_quality', 'label': _('Feedback on quality') },
                { 'field': 'general_issues', 'label': _('General issues') },
                { 'field': 'timely', 'label': _('Timely') },
                { 'field': 'relevant_information', 'label': _('Relevant Information') },
                { 'field': 'required_quality_management_certificates', 'label': _('Required quality management certificates') },
                { 'field': 'reliability_on_delivery_times', 'label': _('Reliability on delivery times') },
                { 'field': 'reliability_of_quantities', 'label': _('Reliability of quantities') },
                { 'field': 'information_on_status_of_order', 'label': _('Information on status of order') },
                { 'field': 'all_required_documentation_invoice_packing_list_etc', 'label': _('All required documentation (invoice, packing list etc)') },
                { 'field': 'prices__competitiveness', 'label': _('Prices / Competitiveness') },
                { 'field': 'flexibility', 'label': _('Flexibility') },
                { 'field': 'information_on_balance', 'label': _('Information on balance') }
            ]
        else:
            # Local external customer questions
            context.rating_questions = [
                { 'field': 'product_packaging_cleanliness_and_quality', 'label': _('Product Packaging Cleanliness and Quality') },
                { 'field': 'state_of_the_products_when_they_reach_you', 'label': _('State of the Products When They Reach You') },
                { 'field': 'meet_required_needs', 'label': _('Meet Required Needs') },
                { 'field': 'meeting_needs_in_a_timely_manner', 'label': _('Meeting Needs in a Timely Manner') },
                { 'field': 'distribution_and_collection_system', 'label': _('Distribution and Collection System') },
                { 'field': 'speed_of_problem_solving', 'label': _('Speed of Problem Solving') },
                { 'field': 'product_prices_to_the_consumer', 'label': _('Product Prices to The Consumer') },
                { 'field': 'discount_rates_granted_to_you', 'label': _('Discount Rates Granted to You') },
                { 'field': 'regular_sales_representative_visits', 'label': _('Regular Sales Representative Visits') },
                { 'field': 'regularity_of_sales_supervisor_visits', 'label': _('Regularity of Sales Supervisor Visits') },
                { 'field': 'consumer_satisfaction_with_products', 'label': _('Consumer Satisfaction with Products') },
                { 'field': 'billing_system_and_its_accuracy', 'label': _('Billing System and its Accuracy') }
            ]
        
        context.rating_options = [
            {'value': 5, 'label': _('Excellent')},
            {'value': 4, 'label': _('Very Good')},
            {'value': 3, 'label': _('Good')},
            {'value': 2, 'label': _('Acceptable')},
            {'value': 1, 'label': _('Unacceptable')}
        ]
        
        context.no_cache = 1
        
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), _("Customer Satisfaction Form Error"))
        context.error = _("Invalid or expired link")
    
    return context


@frappe.whitelist(allow_guest=True)
def submit_satisfaction_form(data):
    """Submit customer satisfaction form"""
    try:
        data = json.loads(data)
        
        # Debug: Log received data to ensure all fields are captured
        frappe.log_error(f"Form submission data: {json.dumps(data, indent=2)}", "Customer Satisfaction Form Data")
        
        # Validate token
        token = data.get('token')
        if not token:
            frappe.throw(_("Invalid token"))
        
        token_data = json.loads(frappe.safe_decode(token))
        
        # Get customer and company to determine type
        customer = token_data.get('customer')
        company = token_data.get('company')
        customer_doc = frappe.get_doc('Customer', customer)

        # Define required rating fields based on 4 types
        if company == "Naturetex":
            required_fields = [
                'sewing_quality_of_ready_made_garments',
                'sewing_quality_of_dolls',
                'quality_of_fabric__color',
                'quality_of_packing',
                'quality_of_shipping_related_issues',
                'quality_of_certification_related_issues',
                'offers',
                'orders_confirmation',
                'general_issue',
                'regular_reports_weekly_monthly',
                'reliability_on_confirmed_delivery_times',
                'reliability_on_ordered_quantities',
                'information_on_status_of_orders',
                'documentation_of_deliveries',
                'prices_and_competitiveness',
                'flexibility_about',
                'flexibility_patternlap_dipssamples',
                'lead_time_and_quality'
            ]
        elif customer_doc.is_internal_customer:
            required_fields = [
                'completion_of_documents_and_data_ent_with_the_goods',
                'condition_and_quality_of_the_goods_and_packages_received',
                'timely_fulfillment_of_internal_requests',
                'accessible_support_and_prompt_document_related_communication',
                'quick_problem_resolution'
            ]
        elif getattr(customer_doc, 'customer_type', None) == 'Export':
            required_fields = [
                'quality_of_different_items',
                'diversity_of_products',
                'quality_of_packaging',
                'related_certification',
                'monthly_offers',
                'flexibility_in_orders',
                'feedback_on_quality',
                'general_issues',
                'timely',
                'relevant_information',
                'required_quality_management_certificates',
                'reliability_on_delivery_times',
                'reliability_of_quantities',
                'information_on_status_of_order',
                'all_required_documentation_invoice_packing_list_etc',
                'prices__competitiveness',
                'flexibility',
                'information_on_balance'
            ]
        else:
            required_fields = [
                'product_packaging_cleanliness_and_quality',
                'state_of_the_products_when_they_reach_you',
                'meet_required_needs',
                'meeting_needs_in_a_timely_manner',
                'distribution_and_collection_system',
                'speed_of_problem_solving',
                'product_prices_to_the_consumer',
                'discount_rates_granted_to_you',
                'regular_sales_representative_visits',
                'regularity_of_sales_supervisor_visits',
                'consumer_satisfaction_with_products',
                'billing_system_and_its_accuracy'
            ]
        
        # Validate required rating fields exist in payload
        missing = [f for f in required_fields if f'rating_{f}' not in data or data.get(f'rating_{f}') in (None, '', 0)]
        if missing:
            frappe.throw(_("Please rate all required questions."))
        
        # Create satisfaction record with explicit values to override defaults
        doc_dict = {
            'doctype': 'Local Customer Satisfaction',
            'company': token_data.get('company'),
            'customer': token_data.get('customer'),
            'date': frappe.utils.nowdate(),
            'is_internal_customer': customer_doc.is_internal_customer
        }
        
        # Add rating values directly to the dict to avoid Rating field defaults
        for field in required_fields:
            raw_val = data.get(f'rating_{field}')
            try:
                frontend_value = int(raw_val)  # 1-5 from frontend (1=bad, 5=excellent)
            except Exception:
                frappe.throw(_("Invalid rating value"))
            if frontend_value < 1 or frontend_value > 5:
                frappe.throw(_("Invalid rating value"))
            # Convert frontend rating to Frappe Rating field decimal value
            # Frontend: 1=bad, 2=acceptable, 3=good, 4=very good, 5=excellent
            # Frappe: 0.2=1star, 0.4=2stars, 0.6=3stars, 0.8=4stars, 1.0=5stars
            frappe_value = frontend_value * 0.2
            doc_dict[field] = frappe_value
        
        # Create document from dict (this bypasses the Rating field defaults)
        doc = frappe.get_doc(doc_dict)
        
        # Map notes fields for all possible fields across all types
        all_possible_fields = [
            # Local external
            'product_packaging_cleanliness_and_quality',
            'state_of_the_products_when_they_reach_you',
            'meet_required_needs',
            'meeting_needs_in_a_timely_manner',
            'distribution_and_collection_system',
            'speed_of_problem_solving',
            'product_prices_to_the_consumer',
            'discount_rates_granted_to_you',
            'regular_sales_representative_visits',
            'regularity_of_sales_supervisor_visits',
            'consumer_satisfaction_with_products',
            'billing_system_and_its_accuracy',
            # Internal
            'completion_of_documents_and_data_ent_with_the_goods',
            'condition_and_quality_of_the_goods_and_packages_received',
            'timely_fulfillment_of_internal_requests',
            'accessible_support_and_prompt_document_related_communication',
            'quick_problem_resolution',
            # Export
            'quality_of_different_items',
            'diversity_of_products',
            'quality_of_packaging',
            'related_certification',
            'monthly_offers',
            'flexibility_in_orders',
            'feedback_on_quality',
            'general_issues',
            'timely',
            'relevant_information',
            'required_quality_management_certificates',
            'reliability_on_delivery_times',
            'reliability_of_quantities',
            'information_on_status_of_order',
            'all_required_documentation_invoice_packing_list_etc',
            'prices__competitiveness',
            'flexibility',
            'information_on_balance',
            # Naturetex
            'sewing_quality_of_ready_made_garments',
            'sewing_quality_of_dolls',
            'quality_of_fabric__color',
            'quality_of_packing',
            'quality_of_shipping_related_issues',
            'quality_of_certification_related_issues',
            'offers',
            'orders_confirmation',
            'general_issue',
            'regular_reports_weekly_monthly',
            'reliability_on_confirmed_delivery_times',
            'reliability_on_ordered_quantities',
            'information_on_status_of_orders',
            'documentation_of_deliveries',
            'prices_and_competitiveness',
            'flexibility_about',
            'flexibility_patternlap_dipssamples',
            'lead_time_and_quality'
        ]

        for field in all_possible_fields:
            notes_key = f'{field}_notes'
            if notes_key in data and data.get(notes_key):
                value = data.get(notes_key)
                # Prefer DocType field '<field>_note' when present; fallback to '<field>_notes'
                target_field_note = f'{field}_note'
                target_field_notes = f'{field}_notes'
                if getattr(doc.meta, 'get_field', None) and doc.meta.get_field(target_field_note):
                    setattr(doc, target_field_note, value)
                elif getattr(doc.meta, 'get_field', None) and doc.meta.get_field(target_field_notes):
                    setattr(doc, target_field_notes, value)
                else:
                    # Explicit special-case internal mismatches already covered by _note naming
                    setattr(doc, target_field_note, value)
        
        # Set suggestions and dissatisfaction reasons
        doc.suggestions = data.get('suggestions', '')
        doc.dissatisfaction_reasons = data.get('dissatisfaction_reasons', '')
        
        doc.flags.ignore_permissions = True
        doc.insert()
        
        # Debug: Log what was actually saved to ERPNext
        saved_data = {}
        for field in doc.meta.fields:
            if field.fieldtype not in ['Section Break', 'Column Break', 'HTML']:
                saved_data[field.fieldname] = getattr(doc, field.fieldname, None)
        
        frappe.log_error(f"Saved to ERPNext: {json.dumps(saved_data, indent=2, default=str)}", "Customer Satisfaction Saved Data")
        
        return {
            'success': True,
            'message': _('Thank you for your feedback!')
        }
        
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), _("Customer Satisfaction Submission Error"))
        return {
            'success': False,
            'message': _('An error occurred. Please try again.')
        }