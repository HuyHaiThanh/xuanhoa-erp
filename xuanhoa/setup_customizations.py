#!/usr/bin/env python3
"""
Script để setup Property Setters cho Xuân Hòa customizations
Chạy: bench --site demo.localhost execute xuanhoa.setup_customizations
"""

import frappe

def setup_customer_customizations():
    """Ẩn các fields không cần thiết trong Customer"""
    print("Setting up Customer customizations...")
    
    visible_fields = [
        "customer_name",
        "customer_type", 
        "customer_group",
        "territory",
        "mobile_no",
        "primary_address"
    ]
    
    # Get all fields in Customer
    meta = frappe.get_meta("Customer")
    
    for df in meta.fields:
        if df.fieldname not in visible_fields and not df.hidden:
            # Hide field
            frappe.make_property_setter({
                "doctype": "Customer",
                "fieldname": df.fieldname,
                "property": "hidden",
                "value": 1,
                "property_type": "Check"
            })
            print(f"  Hidden: {df.fieldname}")

def setup_supplier_customizations():
    """Ẩn các fields không cần thiết trong Supplier"""
    print("Setting up Supplier customizations...")
    
    visible_fields = [
        "supplier_name",
        "supplier_group",
        "mobile_no",
        "primary_address"
    ]
    
    meta = frappe.get_meta("Supplier")
    
    for df in meta.fields:
        if df.fieldname not in visible_fields and not df.hidden:
            frappe.make_property_setter({
                "doctype": "Supplier",
                "fieldname": df.fieldname,
                "property": "hidden",
                "value": 1,
                "property_type": "Check"
            })
            print(f"  Hidden: {df.fieldname}")

def setup_item_customizations():
    """Ẩn các fields không cần thiết trong Item"""
    print("Setting up Item customizations...")
    
    visible_fields = [
        "item_code",
        "item_name",
        "item_group",
        "stock_uom",
        "is_stock_item",
        "is_sales_item",
        "is_purchase_item",
        "standard_rate",
        "default_supplier"
    ]
    
    meta = frappe.get_meta("Item")
    
    # First, ensure item_name is NOT hidden and is editable in quick entry
    frappe.make_property_setter({
        "doctype": "Item",
        "fieldname": "item_name",
        "property": "hidden",
        "value": 0,
        "property_type": "Check"
    })
    
    # Make item_name appear in quick entry form
    frappe.make_property_setter({
        "doctype": "Item",
        "fieldname": "item_name",
        "property": "in_list_view",
        "value": 1,
        "property_type": "Check"
    })
    print(f"  Shown: item_name")
    
    for df in meta.fields:
        if df.fieldname not in visible_fields and not df.hidden:
            frappe.make_property_setter({
                "doctype": "Item",
                "fieldname": df.fieldname,
                "property": "hidden",
                "value": 1,
                "property_type": "Check"
            })
            print(f"  Hidden: {df.fieldname}")

def setup_sales_invoice_customizations():
    """Ẩn các fields không cần thiết trong Sales Invoice"""
    print("Setting up Sales Invoice customizations...")
    
    visible_fields = [
        "naming_series",  # Required with default
        "customer",
        "posting_date",
        "items",
        "grand_total",
        "outstanding_amount",
        "status",
        "update_stock",  # Important!
        "company",  # Required
        "currency"  # Required
    ]
    
    # Fields that are required and cannot be hidden
    required_fields = ["naming_series", "company", "currency", "conversion_rate"]
    
    meta = frappe.get_meta("Sales Invoice")
    
    for df in meta.fields:
        # Skip if visible or already hidden or required
        if df.fieldname in visible_fields or df.hidden or df.reqd or df.fieldname in required_fields:
            continue
        
        try:
            frappe.make_property_setter({
                "doctype": "Sales Invoice",
                "fieldname": df.fieldname,
                "property": "hidden",
                "value": 1,
                "property_type": "Check"
            })
            print(f"  Hidden: {df.fieldname}")
        except Exception as e:
            print(f"  Skip: {df.fieldname} - {str(e)[:50]}")

def setup_purchase_invoice_customizations():
    """Ẩn các fields không cần thiết trong Purchase Invoice"""
    print("Setting up Purchase Invoice customizations...")
    
    visible_fields = [
        "naming_series",  # Required
        "supplier",
        "posting_date",
        "bill_no",
        "items",
        "grand_total",
        "status",
        "update_stock",  # Important!
        "company",  # Required
        "currency"  # Required
    ]
    
    required_fields = ["naming_series", "company", "currency", "conversion_rate"]
    
    meta = frappe.get_meta("Purchase Invoice")
    
    for df in meta.fields:
        if df.fieldname in visible_fields or df.hidden or df.reqd or df.fieldname in required_fields:
            continue
        
        try:
            frappe.make_property_setter({
                "doctype": "Purchase Invoice",
                "fieldname": df.fieldname,
                "property": "hidden",
                "value": 1,
                "property_type": "Check"
            })
            print(f"  Hidden: {df.fieldname}")
        except Exception as e:
            print(f"  Skip: {df.fieldname} - {str(e)[:50]}")

def setup_payment_entry_customizations():
    """Ẩn các fields không cần thiết trong Payment Entry"""
    print("Setting up Payment Entry customizations...")
    
    visible_fields = [
        "naming_series",  # Required
        "payment_type",
        "posting_date",
        "party_type",  # Required
        "party",
        "paid_amount",
        "received_amount",  # Required for calculation
        "paid_from",  # Required
        "paid_to",  # Required
        "references",
        "remarks",
        "company"  # Required
    ]
    
    required_fields = ["naming_series", "payment_type", "party_type", "company", 
                      "paid_from", "paid_to", "paid_amount", "received_amount"]
    
    meta = frappe.get_meta("Payment Entry")
    
    for df in meta.fields:
        if df.fieldname in visible_fields or df.hidden or df.reqd or df.fieldname in required_fields:
            continue
        
        try:
            frappe.make_property_setter({
                "doctype": "Payment Entry",
                "fieldname": df.fieldname,
                "property": "hidden",
                "value": 1,
                "property_type": "Check"
            })
            print(f"  Hidden: {df.fieldname}")
        except Exception as e:
            print(f"  Skip: {df.fieldname} - {str(e)[:50]}")

def execute():
    """Main execution"""
    print("\n" + "="*60)
    print("🚀 SETTING UP XUÂN HÒA CUSTOMIZATIONS")
    print("="*60 + "\n")
    
    frappe.set_user("Administrator")
    
    setup_customer_customizations()
    setup_supplier_customizations()
    setup_item_customizations()
    setup_sales_invoice_customizations()
    setup_purchase_invoice_customizations()
    setup_payment_entry_customizations()
    
    frappe.db.commit()
    
    print("\n" + "="*60)
    print("✅ CUSTOMIZATIONS APPLIED SUCCESSFULLY!")
    print("="*60 + "\n")
    print("Reload your browser to see changes.")

if __name__ == "__main__":
    execute()
