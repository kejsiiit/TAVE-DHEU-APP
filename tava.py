import streamlit as st
import time

# 1. Page Configuration
st.set_page_config(page_title="Tava & Dhe - Premium Delivery", page_icon="🍲", layout="centered")

# 2. Aesthetic Light Pink & Modern Pastel Styling
st.markdown("""
    <style>
    /* Main background color set to soft light pink */
    .stApp { background-color: #FFF0F5; } 
    
    /* Elegant typography and soft rose accents */
    h1, h2, h3 { color: #D1477A; font-family: 'Poppins', sans-serif; font-weight: 700; }
    
    /* Modern, rounded pink buttons */
    .stButton>button { 
        background-color: #E05A88; 
        color: white; 
        border-radius: 25px; 
        border: none;
        padding: 12px 24px;
        font-weight: 600;
        width: 100%;
        box-shadow: 0 4px 10px rgba(224, 90, 136, 0.2);
        transition: all 0.3s ease;
    }
    .stButton>button:hover { 
        background-color: #D1477A; 
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 6px 15px rgba(224, 90, 136, 0.3);
    }
    
    /* Premium, clean white cards for food items */
    .food-card { 
        background-color: #ffffff; 
        padding: 22px; 
        border-radius: 20px; 
        box-shadow: 0 8px 20px rgba(209, 71, 122, 0.05);
        margin-bottom: 20px;
        border-left: 6px solid #E05A88;
    }
    
    /* Styled status boxes for tracking */
    .status-card {
        background-color: #ffffff;
        padding: 15px 20px;
        border-radius: 15px;
        border: 1px solid #FFE4E1;
        margin-bottom: 10px;
    }
    </style>
""", unsafe_allow_html=True)

# App Header
st.title("🎀 Tava & Dhe")
st.subheader("Traditional Clay-Baked Dishes meets Soft Pastel Aesthetics ✨")
st.write("---")

# Session State for Page Navigation
if 'page' not in st.session_state:
    st.session_state.page = 'menu'
if 'cart' not in st.session_state:
    st.session_state.cart = {}

# --- PAGE 1: AESTHETIC MENU ---
if st.session_state.page == 'menu':
    st.markdown("### 📋 Explore Our Premium Menu")
    
    menu_items = {
        "Tavë Dheu Tradicionale e Tiranës": {"desc": "Authentic veal, local cottage cheese, garlic, and signature spices.", "price": 650},
        "Tavë Dheu me Mish Qengji": {"desc": "Tender lamb baked slowly in a traditional wood-fired oven.", "price": 800},
        "Tavë Dheu Vegjetariane": {"desc": "Baked seasonal vegetables topped with melted rich local cheeses.", "price": 500}
    }
    
    for item, info in menu_items.items():
        st.markdown(f"""
        <div class="food-card">
            <strong style="font-size: 19px; color: #D1477A;">{item}</strong><br>
            <span style="color: #777; font-size: 14px; display: inline-block; margin-top: 5px;">{info['desc']}</span><br>
            <strong style="color: #E05A88; font-size: 16px; display: inline-block; margin-top: 8px;">Price: {info['price']} ALL</strong>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button(f"Add to Cart ✨", key=item):
            st.session_state.cart[item] = st.session_state.cart.get(item, 0) + 1
            st.toast(f"💖 Added {item} to your order!")
            
    st.write("---")
    
    if st.session_state.cart:
        st.markdown("### 🛒 Your Order Details")
        total = 0
        for item, qty in st.session_state.cart.items():
            subtotal = qty * menu_items[item]['price']
            total += subtotal
            st.write(f"🌸 *{item}* x{qty} — {subtotal} ALL")
        
        st.markdown(f"### Total Amount: {total} ALL")
        
        if st.button("Proceed to Checkout & Tracking ➔"):
            st.session_state.page = 'checkout'
            st.rerun()

# --- PAGE 2: CHECKOUT ---
elif st.session_state.page == 'checkout':
    st.markdown("### 📍 Delivery Details & Order Tracking")
    
    with st.form("delivery_form"):
        name = st.text_input("Full Name", placeholder="e.g., Emily Hoxha")
        address = st.text_input("Delivery Address (Tirana)", placeholder="e.g., Rruga Sami Frashëri, No. 12")
        phone = st.text_input("Phone Number", placeholder="06X XX XX XXX")
        
        payment_method = st.radio("Choose Payment Method:", ('Cash on Delivery', 'Credit Card (In-App Payment)'))
        
        st.write("🎁 Loyalty Program: This order adds +1 pink point to your profile!")
        
        submit = st.form_submit_button("Confirm & Track My Order 🚀")
        
        if submit:
            if not name or not address or not phone:
                st.error("Please fill in all the required fields to track your order.")
            else:
                st.session_state.page = 'tracking'
                st.rerun()

# --- PAGE 3: ORDER TRACKING (Enhanced Visual Feature) ---
elif st.session_state.page == 'tracking':
    st.markdown("### 🛵 Live Order Tracking")
    st.write("Keep this page open to track your warm clay-baked tray in real-time!")
    
    # Live tracking container simulator
    progress_bar = st.progress(0)
    status_box = st.empty()
    
    steps = [
        {"progress": 25, "html": "<div class='status-card'><b style='color:#E05A88;'>Step 1:</b> 👩‍🍳 Our chefs have accepted your order and are prepping the clay dish...</div>"},
        {"progress": 50, "html": "<div class='status-card'><b style='color:#E05A88;'>Step 2:</b> 🔥 The tray is baking in the oven and bubbling to perfection...</div>"},
        {"progress": 75, "html": "<div class='status-card'><b style='color:#E05A88;'>Step 3:</b> 🛵 Handed over to our eco-friendly electric courier! Driving your way...</div>"},
        {"progress": 100, "html": "<div class='status-card' style='border-left: 5px solid #4CAF50;'><b style='color:#4CAF50;'>Step 4:</b> 🎉 Arrived! Your fresh, steaming-hot order is at your door. Enjoy! 🍲</div>"}
    ]
    
    # Simulating the progress moving forward automatically
    for step in steps:
        status_box.markdown(step["html"], unsafe_allow_html=True)
        progress_bar.progress(step["progress"])
        time.sleep(2.5) # Simulates time passing between tracking phases
        
    st.balloons()
    
    if st.button("Place Another Order"):
        st.session_state.cart = {}
        st.session_state.page = 'menu'
        st.rerun()
