// Copyright (c) 2025, Amr Basha and contributors
// For license information, please see license.txt

frappe.ui.form.on("Local Customer Satisfaction", {
    refresh(frm) {
        // Calculate and display overall average indicator
        calculate_overall_average(frm);
    },
    
    onload(frm) {
        // Calculate overall average on form load
        calculate_overall_average(frm);
    }
});

// Add trigger for all rating fields to recalculate on change
frappe.ui.form.on("Local Customer Satisfaction", {
    // Naturetex fields
    sewing_quality_of_ready_made_garments: function(frm) { calculate_overall_average(frm); },
    sewing_quality_of_dolls: function(frm) { calculate_overall_average(frm); },
    quality_of_fabric__color: function(frm) { calculate_overall_average(frm); },
    quality_of_packing: function(frm) { calculate_overall_average(frm); },
    quality_of_shipping_related_issues: function(frm) { calculate_overall_average(frm); },
    quality_of_certification_related_issues: function(frm) { calculate_overall_average(frm); },
    offers: function(frm) { calculate_overall_average(frm); },
    orders_confirmation: function(frm) { calculate_overall_average(frm); },
    general_issue: function(frm) { calculate_overall_average(frm); },
    regular_reports_weekly_monthly: function(frm) { calculate_overall_average(frm); },
    reliability_on_confirmed_delivery_times: function(frm) { calculate_overall_average(frm); },
    reliability_on_ordered_quantities: function(frm) { calculate_overall_average(frm); },
    information_on_status_of_orders: function(frm) { calculate_overall_average(frm); },
    documentation_of_deliveries: function(frm) { calculate_overall_average(frm); },
    prices_and_competitiveness: function(frm) { calculate_overall_average(frm); },
    flexibility_about: function(frm) { calculate_overall_average(frm); },
    flexibility_patternlap_dipssamples: function(frm) { calculate_overall_average(frm); },
    lead_time_and_quality: function(frm) { calculate_overall_average(frm); },
    
    // Internal customer fields
    completion_of_documents_and_data_ent_with_the_goods: function(frm) { calculate_overall_average(frm); },
    condition_and_quality_of_the_goods_and_packages_received: function(frm) { calculate_overall_average(frm); },
    timely_fulfillment_of_internal_requests: function(frm) { calculate_overall_average(frm); },
    accessible_support_and_prompt_document_related_communication: function(frm) { calculate_overall_average(frm); },
    quick_problem_resolution: function(frm) { calculate_overall_average(frm); },
    
    // Export customer fields
    quality_of_different_items: function(frm) { calculate_overall_average(frm); },
    diversity_of_products: function(frm) { calculate_overall_average(frm); },
    quality_of_packaging: function(frm) { calculate_overall_average(frm); },
    related_certification: function(frm) { calculate_overall_average(frm); },
    monthly_offers: function(frm) { calculate_overall_average(frm); },
    flexibility_in_orders: function(frm) { calculate_overall_average(frm); },
    feedback_on_quality: function(frm) { calculate_overall_average(frm); },
    general_issues: function(frm) { calculate_overall_average(frm); },
    timely: function(frm) { calculate_overall_average(frm); },
    relevant_information: function(frm) { calculate_overall_average(frm); },
    required_quality_management_certificates: function(frm) { calculate_overall_average(frm); },
    reliability_on_delivery_times: function(frm) { calculate_overall_average(frm); },
    reliability_of_quantities: function(frm) { calculate_overall_average(frm); },
    information_on_status_of_order: function(frm) { calculate_overall_average(frm); },
    all_required_documentation_invoice_packing_list_etc: function(frm) { calculate_overall_average(frm); },
    prices__competitiveness: function(frm) { calculate_overall_average(frm); },
    flexibility: function(frm) { calculate_overall_average(frm); },
    information_on_balance: function(frm) { calculate_overall_average(frm); },
    
    // Local customer fields
    product_packaging_cleanliness_and_quality: function(frm) { calculate_overall_average(frm); },
    state_of_the_products_when_they_reach_you: function(frm) { calculate_overall_average(frm); },
    meet_required_needs: function(frm) { calculate_overall_average(frm); },
    meeting_needs_in_a_timely_manner: function(frm) { calculate_overall_average(frm); },
    distribution_and_collection_system: function(frm) { calculate_overall_average(frm); },
    speed_of_problem_solving: function(frm) { calculate_overall_average(frm); },
    product_prices_to_the_consumer: function(frm) { calculate_overall_average(frm); },
    discount_rates_granted_to_you: function(frm) { calculate_overall_average(frm); },
    regular_sales_representative_visits: function(frm) { calculate_overall_average(frm); },
    regularity_of_sales_supervisor_visits: function(frm) { calculate_overall_average(frm); },
    consumer_satisfaction_with_products: function(frm) { calculate_overall_average(frm); },
    billing_system_and_its_accuracy: function(frm) { calculate_overall_average(frm); }
});

function calculate_overall_average(frm) {
    // Get all possible rating fields
    const all_rating_fields = [
        // Naturetex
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
        'lead_time_and_quality',
        // Internal
        'completion_of_documents_and_data_ent_with_the_goods',
        'condition_and_quality_of_the_goods_and_packages_received',
        'timely_fulfillment_of_internal_requests',
        'accessible_support_and_prompt_document_related_communication',
        'quick_problem_resolution',
        // Export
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
        // Local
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
    ];
    
    let total_rating = 0;
    let count = 0;
    
    // Calculate average from non-zero ratings
    all_rating_fields.forEach(field => {
        const value = frm.doc[field];
        if (value && value > 0) {
            // Convert from 0.2-1.0 to 1-5 scale
            total_rating += (value / 0.2);
            count++;
        }
    });
    
    if (count > 0) {
        const average_rating = total_rating / count; // 1-5 scale
        const average_percent = (average_rating / 5) * 100;
        
        // Determine rating category and color
        let rating_category = '';
        let indicator_color = 'grey';
        
        if (average_rating >= 4.5) {
            rating_category = 'Excellent';
            indicator_color = 'green';
        } else if (average_rating >= 3.5) {
            rating_category = 'Very Good';
            indicator_color = 'blue';
        } else if (average_rating >= 2.5) {
            rating_category = 'Good';
            indicator_color = 'orange';
        } else if (average_rating >= 1.5) {
            rating_category = 'Acceptable';
            indicator_color = 'yellow';
        } else {
            rating_category = 'Unacceptable';
            indicator_color = 'red';
        }
        
        // Set indicator at the top of the form
        frm.page.set_indicator(
            `Overall: ${rating_category} (${average_percent.toFixed(1)}%)`,
            indicator_color
        );
    } else {
        // No ratings yet
        frm.page.set_indicator('No ratings yet', 'grey');
    }
}

// List View Settings
frappe.listview_settings['Local Customer Satisfaction'] = {
    add_fields: [
        "company", "customer", "date", "is_internal_customer",
        // Naturetex fields
        "sewing_quality_of_ready_made_garments", "sewing_quality_of_dolls",
        "quality_of_fabric__color", "quality_of_packing",
        "quality_of_shipping_related_issues", "quality_of_certification_related_issues",
        "offers", "orders_confirmation", "general_issue", "regular_reports_weekly_monthly",
        "reliability_on_confirmed_delivery_times", "reliability_on_ordered_quantities",
        "information_on_status_of_orders", "documentation_of_deliveries",
        "prices_and_competitiveness", "flexibility_about",
        "flexibility_patternlap_dipssamples", "lead_time_and_quality",
        // Internal fields
        "completion_of_documents_and_data_ent_with_the_goods",
        "condition_and_quality_of_the_goods_and_packages_received",
        "timely_fulfillment_of_internal_requests",
        "accessible_support_and_prompt_document_related_communication",
        "quick_problem_resolution",
        // Export fields
        "quality_of_different_items", "diversity_of_products", "quality_of_packaging",
        "related_certification", "monthly_offers", "flexibility_in_orders",
        "feedback_on_quality", "general_issues", "timely", "relevant_information",
        "required_quality_management_certificates", "reliability_on_delivery_times",
        "reliability_of_quantities", "information_on_status_of_order",
        "all_required_documentation_invoice_packing_list_etc",
        "prices__competitiveness", "flexibility", "information_on_balance",
        // Local fields
        "product_packaging_cleanliness_and_quality",
        "state_of_the_products_when_they_reach_you",
        "meet_required_needs", "meeting_needs_in_a_timely_manner",
        "distribution_and_collection_system", "speed_of_problem_solving",
        "product_prices_to_the_consumer", "discount_rates_granted_to_you",
        "regular_sales_representative_visits", "regularity_of_sales_supervisor_visits",
        "consumer_satisfaction_with_products", "billing_system_and_its_accuracy"
    ],
    
    get_indicator: function(doc) {
        // Get all possible rating fields
        const all_rating_fields = [
            // Naturetex
            'sewing_quality_of_ready_made_garments', 'sewing_quality_of_dolls', 
            'quality_of_fabric__color', 'quality_of_packing', 
            'quality_of_shipping_related_issues', 'quality_of_certification_related_issues',
            'offers', 'orders_confirmation', 'general_issue', 'regular_reports_weekly_monthly',
            'reliability_on_confirmed_delivery_times', 'reliability_on_ordered_quantities',
            'information_on_status_of_orders', 'documentation_of_deliveries',
            'prices_and_competitiveness', 'flexibility_about', 
            'flexibility_patternlap_dipssamples', 'lead_time_and_quality',
            // Internal
            'completion_of_documents_and_data_ent_with_the_goods',
            'condition_and_quality_of_the_goods_and_packages_received',
            'timely_fulfillment_of_internal_requests',
            'accessible_support_and_prompt_document_related_communication',
            'quick_problem_resolution',
            // Export
            'quality_of_different_items', 'diversity_of_products', 'quality_of_packaging',
            'related_certification', 'monthly_offers', 'flexibility_in_orders',
            'feedback_on_quality', 'general_issues', 'timely', 'relevant_information',
            'required_quality_management_certificates', 'reliability_on_delivery_times',
            'reliability_of_quantities', 'information_on_status_of_order',
            'all_required_documentation_invoice_packing_list_etc',
            'prices__competitiveness', 'flexibility', 'information_on_balance',
            // Local
            'product_packaging_cleanliness_and_quality',
            'state_of_the_products_when_they_reach_you',
            'meet_required_needs', 'meeting_needs_in_a_timely_manner',
            'distribution_and_collection_system', 'speed_of_problem_solving',
            'product_prices_to_the_consumer', 'discount_rates_granted_to_you',
            'regular_sales_representative_visits', 'regularity_of_sales_supervisor_visits',
            'consumer_satisfaction_with_products', 'billing_system_and_its_accuracy'
        ];
        
        let total_rating = 0;
        let count = 0;
        
        // Calculate average from non-zero ratings
        all_rating_fields.forEach(field => {
            const value = doc[field];
            if (value && value > 0) {
                // Convert from 0.2-1.0 to 1-5 scale
                total_rating += (value / 0.2);
                count++;
            }
        });
        
        if (count > 0) {
            const average_rating = total_rating / count; // 1-5 scale
            
            // Determine rating category and color
            if (average_rating >= 4.5) {
                return [__("Excellent"), "green", "average_rating,>=,4.5"];
            } else if (average_rating >= 3.5) {
                return [__("Very Good"), "blue", "average_rating,>=,3.5"];
            } else if (average_rating >= 2.5) {
                return [__("Good"), "orange", "average_rating,>=,2.5"];
            } else if (average_rating >= 1.5) {
                return [__("Acceptable"), "yellow", "average_rating,>=,1.5"];
            } else {
                return [__("Unacceptable"), "red", "average_rating,<,1.5"];
            }
        } else {
            return [__("No Ratings"), "grey", ""];
        }
    }
};