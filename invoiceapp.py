import streamlit as st

st.set_page_config(page_title="Customer Invoice", layout="centered")
st.title("Customer Invoice")

customer = st.text_input("Customer Name")
product = st.text_input("Product Name")
qty = st.number_input("Quantity", min_value=1, step=1, value=1)
price = st.number_input("Price (₹)", min_value=0.0, step=10.0, value=0.0)

if st.button("Generate Invoice", type="primary"):
    subtotal = qty * price
    gst = subtotal * 0.18
    total_amount = subtotal + gst

    st.divider()
    st.subheader("=============== Customer Invoice ================")
    st.write(f"**Your Invoice:** {customer or 'Customer'}")
    st.write(f"**Product Name:** {product or 'Item'}")
    st.write(f"**Quantity:** {qty}")
    st.write(f"**Price:** ₹{price:g}")
    st.write(f"**Subtotal Amount:** ₹{subtotal:g}")
    st.write(f"**GST Amount (18%):** ₹{gst:g}")
    st.markdown(f"### Total Amount: ₹{total_amount:g}")