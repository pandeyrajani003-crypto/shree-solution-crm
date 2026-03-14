import streamlit as st
import pandas as pd
import os

# Branding for Shree Solution
st.set_page_config(page_title="Shree Solution CRM", layout="wide")
st.title("🐾 Shree Solution - Pet Supply CRM")
st.subheader("Gurgaon, Haryana")

# Load or Create Database
DB_FILE = "pet_supply_inventory.csv"
if not os.path.exists(DB_FILE):
    df = pd.DataFrame(columns=["Product Name", "Category", "Quantity", "MRP", "Selling Price", "GST %"])
    df.to_csv(DB_FILE, index=False)
else:
    df = pd.read_csv(DB_FILE)

# Sidebar Navigation
menu = ["Inventory Management", "Customer Directory", "Sales Report"]
choice = st.sidebar.selectbox("Navigation", menu)

if choice == "Inventory Management":
    st.header("📦 Inventory Manager")
    
    # Editable Table
    edited_df = st.data_editor(df, num_rows="dynamic", use_container_width=True)
    
    if st.button("Save Changes"):
        edited_df.to_csv(DB_FILE, index=False)
        st.success("Inventory Updated Successfully!")

    # Quick Add Form
    with st.expander("Add New Product"):
        with st.form("add_form"):
            name = st.text_input("Product Name")
            cat = st.selectbox("Category", ["Food", "Toys", "Medicines", "Accessories", "Grooming"])
            qty = st.number_input("Quantity", min_value=0)
            mrp = st.number_input("MRP (₹)", min_value=0.0)
            sp = st.number_input("Selling Price (₹)", min_value=0.0)
            gst = st.selectbox("GST (%)", [5, 12, 18, 28])
            
            if st.form_submit_button("Add to Stock"):
                new_row = {"Product Name": name, "Category": cat, "Quantity": qty, "MRP": mrp, "Selling Price": sp, "GST %": gst}
                df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
                df.to_csv(DB_FILE, index=False)
                st.rerun()

elif choice == "Customer Directory":
    st.header("👥 Customer Relationship Management")
    st.info("Log customer details for loyalty tracking and WhatsApp marketing.")
    # Placeholder for customer data
    cust_data = pd.DataFrame({
        "Customer Name": ["Rahul Sharma", "Anjali Singh"],
        "Phone": ["98765XXXXX", "9910XXXXXX"],
        "Pet Name": ["Bruno", "Kitty"],
        "Last Purchase": ["Dog Food - 5kg", "Cat Toy"]
    })
    st.table(cust_data)