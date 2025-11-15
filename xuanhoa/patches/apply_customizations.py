"""
Apply customizations từ JSON definitions
"""

import frappe
import json
from pathlib import Path

def apply_customer_customization():
    """Apply Customer customizations"""
    
    # Ẩn fields không cần thiết
    hidden_fields = [
        "default_currency",
        "default_price_list",
        "loyalty_program",
        "sales_team",
        "portal_users",
        "customer_type",
        "tax_id",
        "email_id",
        "payment_terms",
        "credit_limit",
        "disabled"
    ]
    
    for fieldname in hidden_fields:
        if not frappe.db.exists("Property Setter", {
            "doctype_or_field": "DocField",
            "doc_type": "Customer",
            "field_name": fieldname
        }):
            frappe.get_doc({
                "doctype": "Property Setter",
                "doctype_or_field": "DocField",
                "doc_type": "Customer",
                "field_name": fieldname,
                "property": "hidden",
                "value": "1",
                "property_type": "Check"
            }).insert(ignore_permissions=True)
    
    print("✅ Customer customizations applied")

def apply_supplier_customization():
    """Apply Supplier customizations"""
    
    hidden_fields = [
        "default_currency",
        "default_price_list",
        "on_hold",
        "hold_type",
        "warn_rfqs",
        "prevent_rfqs",
        "portal_users",
        "supplier_type",
        "country",
        "email_id",
        "tax_id",
        "payment_terms"
    ]
    
    for fieldname in hidden_fields:
        if not frappe.db.exists("Property Setter", {
            "doctype_or_field": "DocField",
            "doc_type": "Supplier",
            "field_name": fieldname
        }):
            frappe.get_doc({
                "doctype": "Property Setter",
                "doctype_or_field": "DocField",
                "doc_type": "Supplier",
                "field_name": fieldname,
                "property": "hidden",
                "value": "1",
                "property_type": "Check"
            }).insert(ignore_permissions=True)
    
    print("✅ Supplier customizations applied")

def apply_item_customization():
    """Apply Item customizations"""
    
    hidden_fields = [
        "has_variants",
        "variant_based_on",
        "has_batch_no",
        "has_serial_no",
        "warranty_period",
        "end_of_life",
        "default_material_request_type",
        "is_fixed_asset",
        "asset_category",
        "description",
        "opening_stock",
        "valuation_rate",
        "default_warehouse",
        "min_order_qty",
        "safety_stock",
        "lead_time_days",
        "image"
    ]
    
    for fieldname in hidden_fields:
        if not frappe.db.exists("Property Setter", {
            "doctype_or_field": "DocField",
            "doc_type": "Item",
            "field_name": fieldname
        }):
            frappe.get_doc({
                "doctype": "Property Setter",
                "doctype_or_field": "DocField",
                "doc_type": "Item",
                "field_name": fieldname,
                "property": "hidden",
                "value": "1",
                "property_type": "Check"
            }).insert(ignore_permissions=True)
    
    print("✅ Item customizations applied")

def apply_sales_invoice_customization():
    """Apply Sales Invoice customizations"""
    
    # Enable update_stock by default
    if not frappe.db.exists("Property Setter", {
        "doc_type": "Sales Invoice",
        "field_name": "update_stock",
        "property": "default"
    }):
        frappe.get_doc({
            "doctype": "Property Setter",
            "doctype_or_field": "DocField",
            "doc_type": "Sales Invoice",
            "field_name": "update_stock",
            "property": "default",
            "value": "1",
            "property_type": "Check"
        }).insert(ignore_permissions=True)
    
    print("✅ Sales Invoice customizations applied (Update Stock enabled)")

def apply_purchase_invoice_customization():
    """Apply Purchase Invoice customizations"""
    
    # Enable update_stock by default
    if not frappe.db.exists("Property Setter", {
        "doc_type": "Purchase Invoice",
        "field_name": "update_stock",
        "property": "default"
    }):
        frappe.get_doc({
            "doctype": "Property Setter",
            "doctype_or_field": "DocField",
            "doc_type": "Purchase Invoice",
            "field_name": "update_stock",
            "property": "default",
            "value": "1",
            "property_type": "Check"
        }).insert(ignore_permissions=True)
    
    print("✅ Purchase Invoice customizations applied (Update Stock enabled)")

def execute():
    """Main execution function"""
    print("\n" + "="*60)
    print("🎨 APPLYING XUÂN HÒA CUSTOMIZATIONS")
    print("="*60 + "\n")
    
    frappe.set_user("Administrator")
    
    apply_customer_customization()
    apply_supplier_customization()
    apply_item_customization()
    apply_sales_invoice_customization()
    apply_purchase_invoice_customization()
    
    frappe.db.commit()
    
    print("\n" + "="*60)
    print("✅ ALL CUSTOMIZATIONS APPLIED SUCCESSFULLY")
    print("="*60 + "\n")
