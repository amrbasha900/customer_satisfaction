# Copyright (c) 2025, Amr Basha and contributors
# For license information, please see license.txt

import frappe
from frappe import _

def execute(filters=None):
    columns = get_columns(filters)
    data = get_data(filters)
    chart = get_chart_data(data)
    return columns, data, None, chart

def get_columns(filters):
    """Generate dynamic columns based on company and customer type"""
    columns = [
        {
            "fieldname": "customer",
            "label": _("Customer"),
            "fieldtype": "Link",
            "options": "Customer",
            "width": 150
        },
        {
            "fieldname": "customer_name",
            "label": _("Customer Name"),
            "fieldtype": "Data",
            "width": 180
        },
        {
            "fieldname": "customer_type",
            "label": _("Customer Type"),
            "fieldtype": "Data",
            "width": 120
        },
        {
            "fieldname": "company",
            "label": _("Company"),
            "fieldtype": "Link",
            "options": "Company",
            "width": 120
        },
        {
            "fieldname": "date",
            "label": _("Date"),
            "fieldtype": "Date",
            "width": 100
        }
    ]
    
    # Get rating questions based on company and customer type
    rating_fields = get_rating_fields(filters.get('company'), filters.get('customer_type'))
    
    for field_info in rating_fields:
        columns.append({
            "fieldname": field_info['field'],
            "label": _(field_info['label']),
            "fieldtype": "Data",
            "width": 150
        })
    
    # Add average columns
    columns.extend([
        {
            "fieldname": "total_average_percent",
            "label": _("Average %"),
            "fieldtype": "Percent",
            "width": 100
        },
        {
            "fieldname": "total_average_rating",
            "label": _("Overall Rating"),
            "fieldtype": "HTML",
            "width": 150
        },
        {
            "fieldname": "suggestions",
            "label": _("Suggestions"),
            "fieldtype": "Text",
            "width": 200
        },
        {
            "fieldname": "dissatisfaction_reasons",
            "label": _("Dissatisfaction Reasons"),
            "fieldtype": "Text",
            "width": 200
        }
    ])
    
    return columns

def get_rating_fields(company, customer_type):
    """Return rating fields based on company and customer type"""
    
    if company == "Naturetex":
        return [
            {'field': 'sewing_quality_of_ready_made_garments', 'label': 'Sewing Quality of Ready Made Garments'},
            {'field': 'sewing_quality_of_dolls', 'label': 'Sewing Quality of Dolls'},
            {'field': 'quality_of_fabric__color', 'label': 'Quality of Fabric / Color'},
            {'field': 'quality_of_packing', 'label': 'Quality of Packing'},
            {'field': 'quality_of_shipping_related_issues', 'label': 'Quality of Shipping Related Issues'},
            {'field': 'quality_of_certification_related_issues', 'label': 'Quality of Certification Related Issues'},
            {'field': 'offers', 'label': 'Offers'},
            {'field': 'orders_confirmation', 'label': 'Orders Confirmation'},
            {'field': 'general_issue', 'label': 'General Issue'},
            {'field': 'regular_reports_weekly_monthly', 'label': 'Regular Reports (Weekly, Monthly)'},
            {'field': 'reliability_on_confirmed_delivery_times', 'label': 'Reliability on Confirmed Delivery Times'},
            {'field': 'reliability_on_ordered_quantities', 'label': 'Reliability on Ordered Quantities'},
            {'field': 'information_on_status_of_orders', 'label': 'Information on Status of Orders'},
            {'field': 'documentation_of_deliveries', 'label': 'Documentation of Deliveries'},
            {'field': 'prices_and_competitiveness', 'label': 'Prices and Competitiveness'},
            {'field': 'flexibility_about', 'label': 'Flexibility About'},
            {'field': 'flexibility_patternlap_dipssamples', 'label': 'Flexibility (Pattern, Lap Dips, Samples)'},
            {'field': 'lead_time_and_quality', 'label': 'Lead Time and Quality'}
        ]
    elif customer_type == "Internal":
        return [
            {'field': 'completion_of_documents_and_data_ent_with_the_goods', 'label': 'Completion of Documents and Data with the Goods'},
            {'field': 'condition_and_quality_of_the_goods_and_packages_received', 'label': 'Condition and Quality of the Goods and Packages Received'},
            {'field': 'timely_fulfillment_of_internal_requests', 'label': 'Timely Fulfillment of Internal Requests'},
            {'field': 'accessible_support_and_prompt_document_related_communication', 'label': 'Accessible Support and Prompt Communication'},
            {'field': 'quick_problem_resolution', 'label': 'Quick Problem Resolution'}
        ]
    elif customer_type == "Export":
        return [
            {'field': 'quality_of_different_items', 'label': 'Quality of Different Items'},
            {'field': 'diversity_of_products', 'label': 'Diversity of Products'},
            {'field': 'quality_of_packaging', 'label': 'Quality of Packaging'},
            {'field': 'related_certification', 'label': 'Related Certification'},
            {'field': 'monthly_offers', 'label': 'Monthly Offers'},
            {'field': 'flexibility_in_orders', 'label': 'Flexibility in Orders'},
            {'field': 'feedback_on_quality', 'label': 'Feedback on Quality'},
            {'field': 'general_issues', 'label': 'General Issues'},
            {'field': 'timely', 'label': 'Timely'},
            {'field': 'relevant_information', 'label': 'Relevant Information'},
            {'field': 'required_quality_management_certificates', 'label': 'Required Quality Management Certificates'},
            {'field': 'reliability_on_delivery_times', 'label': 'Reliability on Delivery Times'},
            {'field': 'reliability_of_quantities', 'label': 'Reliability of Quantities'},
            {'field': 'information_on_status_of_order', 'label': 'Information on Status of Order'},
            {'field': 'all_required_documentation_invoice_packing_list_etc', 'label': 'All Required Documentation'},
            {'field': 'prices__competitiveness', 'label': 'Prices / Competitiveness'},
            {'field': 'flexibility', 'label': 'Flexibility'},
            {'field': 'information_on_balance', 'label': 'Information on Balance'}
        ]
    else:  # Local
        return [
            {'field': 'product_packaging_cleanliness_and_quality', 'label': 'Product Packaging Cleanliness and Quality'},
            {'field': 'state_of_the_products_when_they_reach_you', 'label': 'State of the Products When They Reach You'},
            {'field': 'meet_required_needs', 'label': 'Meet Required Needs'},
            {'field': 'meeting_needs_in_a_timely_manner', 'label': 'Meeting Needs in a Timely Manner'},
            {'field': 'distribution_and_collection_system', 'label': 'Distribution and Collection System'},
            {'field': 'speed_of_problem_solving', 'label': 'Speed of Problem Solving'},
            {'field': 'product_prices_to_the_consumer', 'label': 'Product Prices to The Consumer'},
            {'field': 'discount_rates_granted_to_you', 'label': 'Discount Rates Granted to You'},
            {'field': 'regular_sales_representative_visits', 'label': 'Regular Sales Representative Visits'},
            {'field': 'regularity_of_sales_supervisor_visits', 'label': 'Regularity of Sales Supervisor Visits'},
            {'field': 'consumer_satisfaction_with_products', 'label': 'Consumer Satisfaction with Products'},
            {'field': 'billing_system_and_its_accuracy', 'label': 'Billing System and its Accuracy'}
        ]

def convert_rating_to_text(rating_value):
    """Convert rating from 0.2-1.0 scale to text"""
    if not rating_value or rating_value == 0:
        return ""
    
    # Convert from 0.2-1.0 to 1-5 scale
    numeric_rating = round(rating_value / 0.2)
    
    rating_map = {
        1: "Unacceptable",
        2: "Acceptable",
        3: "Good",
        4: "Very Good",
        5: "Excellent"
    }
    
    return rating_map.get(numeric_rating, "")

def get_average_rating_category(average_rating):
    """Convert average rating (1-5 scale) to category"""
    if average_rating >= 4.5:
        return "Excellent"
    elif average_rating >= 3.5:
        return "Very Good"
    elif average_rating >= 2.5:
        return "Good"
    elif average_rating >= 1.5:
        return "Acceptable"
    else:
        return "Unacceptable"

def get_rating_html(rating_text):
    """Return HTML formatted rating with background color"""
    color_map = {
        "Excellent": "#28a745",      # Green
        "Very Good": "#007bff",      # Blue
        "Good": "#fd7e14",           # Orange
        "Acceptable": "#ffc107",     # Yellow
        "Unacceptable": "#dc3545"    # Red
    }
    
    bg_color = color_map.get(rating_text, "#6c757d")  # Gray as default
    text_color = "#ffffff" if rating_text != "Acceptable" else "#000000"  # Black text for yellow background
    
    return f'<span style="background-color: {bg_color}; color: {text_color}; padding: 4px 12px; border-radius: 4px; font-weight: 500; display: inline-block; min-width: 100px; text-align: center;">{rating_text}</span>'

def get_data(filters):
    """Get satisfaction records with dynamic filtering"""
    
    # Build WHERE conditions
    conditions = ["1=1"]
    values = {}
    
    if filters.get('company'):
        conditions.append("company = %(company)s")
        values['company'] = filters.get('company')
    
    if filters.get('customer'):
        conditions.append("customer = %(customer)s")
        values['customer'] = filters.get('customer')
    
    if filters.get('from_date'):
        conditions.append("date >= %(from_date)s")
        values['from_date'] = filters.get('from_date')
    
    if filters.get('to_date'):
        conditions.append("date <= %(to_date)s")
        values['to_date'] = filters.get('to_date')
    
    # Get all records
    records = frappe.db.sql(f"""
        SELECT *
        FROM `tabLocal Customer Satisfaction`
        WHERE {' AND '.join(conditions)}
        ORDER BY date DESC, customer
    """, values, as_dict=1)
    
    data = []
    
    for record in records:
        # Get customer details
        customer_doc = frappe.get_cached_doc('Customer', record.customer)
        
        # Determine customer type
        if record.company == "Naturetex":
            determined_customer_type = "Naturetex"
        elif record.is_internal_customer or customer_doc.is_internal_customer:
            determined_customer_type = "Internal"
        elif getattr(customer_doc, 'customer_type', None) == 'Export':
            determined_customer_type = "Export"
        else:
            determined_customer_type = "Local"
        
        # Filter by customer type if specified
        if filters.get('customer_type') and filters.get('customer_type') != determined_customer_type:
            continue
        
        # Get rating fields for this type
        rating_fields = get_rating_fields(record.company, determined_customer_type)
        
        # Calculate average from non-zero ratings
        total_rating = 0
        count = 0
        
        row = {
            'customer': record.customer,
            'customer_name': customer_doc.customer_name,
            'customer_type': determined_customer_type,
            'company': record.company,
            'date': record.date
        }
        
        # Add rating values
        for field_info in rating_fields:
            field_name = field_info['field']
            rating_value = record.get(field_name, 0)
            
            if rating_value and rating_value > 0:
                row[field_name] = convert_rating_to_text(rating_value)
                # Convert to 1-5 scale for average calculation
                total_rating += (rating_value / 0.2)
                count += 1
            else:
                row[field_name] = ""
        
        # Calculate average percentage and rating category
        if count > 0:
            average_rating = total_rating / count  # This is on 1-5 scale
            average_percent = (average_rating / 5) * 100
            row['total_average_percent'] = average_percent
            rating_category = get_average_rating_category(average_rating)
            
            # Store plain text for filtering
            row['_rating_text'] = rating_category
            # Store HTML formatted for display
            row['total_average_rating'] = get_rating_html(rating_category)
        else:
            row['total_average_percent'] = 0
            row['total_average_rating'] = ""
            row['_rating_text'] = ""
        
        # Filter by average range if specified
        average_filter = filters.get('average_range')
        if average_filter:
            if average_filter != row.get('_rating_text', ''):
                continue
        
        # Add suggestions and dissatisfaction reasons
        row['suggestions'] = record.get('suggestions', '') or ''
        row['dissatisfaction_reasons'] = record.get('dissatisfaction_reasons', '') or ''
        
        data.append(row)
    
    return data

def get_chart_data(data):
    """Generate chart data for rating distribution with individual colors"""
    if not data:
        return None
    
    # Count ratings in specific order
    rating_order = ["Excellent", "Very Good", "Good", "Acceptable", "Unacceptable"]
    rating_counts = {rating: 0 for rating in rating_order}
    
    for row in data:
        rating = row.get('_rating_text', '')
        if rating in rating_counts:
            rating_counts[rating] += 1
    
    # Create datasets with individual colors for each bar
    datasets = []
    colors = {
        "Excellent": "#28a745",      # Green
        "Very Good": "#007bff",      # Blue
        "Good": "#fd7e14",           # Orange
        "Acceptable": "#ffc107",     # Yellow
        "Unacceptable": "#dc3545"    # Red
    }
    
    for rating in rating_order:
        datasets.append({
            "name": rating,
            "values": [rating_counts[rating]],
            "chartType": "bar"
        })
    
    return {
        "data": {
            "labels": ["Customer Satisfaction"],
            "datasets": datasets
        },
        "type": "bar",
        "colors": [colors[rating] for rating in rating_order],
        "barOptions": {
            "stacked": 1
        }
    }