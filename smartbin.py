import streamlit as st

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="SmartBin App", layout="centered")

# ---------- USER CREDENTIALS ----------
EMAIL = "john123@gmail.com"
PASSWORD = "john@789"

# ---------- SESSION STATE ----------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

# ---------- LOGIN PAGE ----------
if not st.session_state.logged_in:
    st.markdown(
        """
        <h2 style='text-align: center;'>🔐 SmartBin Login</h2>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<br>", unsafe_allow_html=True)

    email = st.text_input("📧 Email")
    password = st.text_input("🔑 Password", type="password")

    if st.button("Login"):
        if email == EMAIL and password == PASSWORD:
            st.session_state.logged_in = True
            st.success("Login successful!")
            st.rerun()
        else:
            st.error("Invalid email or password")

# ---------- DASHBOARD ----------
else:
    st.markdown(
        """
        <h1 style='text-align: center;'>♻️ SmartBin Dashboard</h1>
        """,
        unsafe_allow_html=True
    )

    # ---------- PROFILE ----------
    st.subheader("👤 My Profile")
    col1, col2 = st.columns([1, 2])

    with col1:
        st.image(
            "https://cdn-icons-png.flaticon.com/512/3135/3135715.png",
            width=120
        )

    with col2:
        st.write("**Name:** John Doe")
        st.write("**Age:** 24")
        st.write("**Email:** john123@gmail.com")

    st.divider()

    # ---------- POINTS ----------
    st.subheader("⭐ My Points")

    paper_points = 120
    plastic_points = 180
    metal_points = 90

    total_points = paper_points + plastic_points + metal_points

    col1, col2, col3 = st.columns(3)
    col1.metric("📄 Paper", paper_points)
    col2.metric("🧴 Plastic", plastic_points)
    col3.metric("🔩 Metal", metal_points)

    st.success(f"🎉 Total Points Collected: {total_points}")

    st.divider()

    # ---------- SMARTBIN LOCATIONS ----------
    st.subheader("📍 Nearby SmartBins")

    smartbins = [
        "SmartBin – City Center",
        "SmartBin – Metro Station",
        "SmartBin – Shopping Mall",
        "SmartBin – University Campus"
    ]

    for bin in smartbins:
        st.write(f"• {bin}")

    st.divider()

    # ---------- COUPONS ----------
    st.subheader("🎁 Redeem Coupons")

    col1, col2 = st.columns(2)

    with col1:
        st.info("🛒 **Conad Supermarket**")
        st.write("• 10% Discount")
        st.write("• Requires 200 points")
        if st.button("Redeem Conad Coupon"):
            st.success("Conad coupon redeemed!")

    with col2:
        st.info("🛍️ **Lidl Store**")
        st.write("• €5 Voucher")
        st.write("• Requires 250 points")
        if st.button("Redeem Lidl Coupon"):
            st.success("Lidl coupon redeemed!")

    st.divider()

    # ---------- LOGOUT ----------
    if st.button("🚪 Logout"):
        st.session_state.logged_in = False
        st.rerun()
