import streamlit as st
import pandas as pd
import joblib
import math

# ==========================================================
# PAGE CONFIGURATION
# ==========================================================

st.set_page_config(
    page_title="PropertyPulse India",
    page_icon="🏠",
    layout="wide"
)

# ==========================================================
# CUSTOM CSS
# ==========================================================

st.markdown("""
<style>

.main {
    background-color: #f7f9fc;
}

/* Main title */
.hero {
    padding: 30px;
    border-radius: 20px;
    background: linear-gradient(
        135deg,
        #ff9933,
        #ffffff,
        #138808
    );
    text-align: center;
    margin-bottom: 25px;
}

.hero h1 {
    color: #111111;
    font-size: 46px;
    font-weight: 800;
}

.hero p {
    color: #333333;
    font-size: 20px;
}

/* Cards */
.card {
    background-color: white;
    padding: 25px;
    border-radius: 18px;
    box-shadow: 0px 5px 20px rgba(0,0,0,0.08);
    margin-bottom: 20px;
}

/* Price */
.price {
    font-size: 42px;
    font-weight: 800;
    color: #138808;
    text-align: center;
}

/* Score */
.score {
    font-size: 32px;
    font-weight: bold;
    text-align: center;
}

/* Section */
.section-title {
    font-size: 28px;
    font-weight: 700;
    margin-top: 20px;
    margin-bottom: 15px;
}

/* Button */
.stButton > button {
    width: 100%;
    border-radius: 12px;
    height: 55px;
    font-size: 20px;
    font-weight: bold;
}

/* Footer */
.footer {
    text-align: center;
    padding: 30px;
    color: gray;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# LOAD MODEL
# ==========================================================

model = joblib.load("house_price_model.pkl")


# ==========================================================
# INDIAN STATES AND CITIES
# ==========================================================

india_locations = {

    "Andhra Pradesh": [
        "Vijayawada",
        "Visakhapatnam",
        "Guntur",
        "Tirupati",
        "Nellore"
    ],

    "Telangana": [
        "Hyderabad",
        "Warangal",
        "Nizamabad",
        "Karimnagar"
    ],

    "Karnataka": [
        "Bengaluru",
        "Mysuru",
        "Mangaluru",
        "Hubballi"
    ],

    "Tamil Nadu": [
        "Chennai",
        "Coimbatore",
        "Madurai",
        "Tiruchirappalli"
    ],

    "Maharashtra": [
        "Mumbai",
        "Pune",
        "Nagpur",
        "Nashik"
    ],

    "Delhi": [
        "New Delhi"
    ],

    "Kerala": [
        "Kochi",
        "Thiruvananthapuram",
        "Kozhikode"
    ],

    "West Bengal": [
        "Kolkata",
        "Howrah"
    ],

    "Gujarat": [
        "Ahmedabad",
        "Surat",
        "Vadodara"
    ],

    "Rajasthan": [
        "Jaipur",
        "Jodhpur",
        "Udaipur"
    ]
}


# ==========================================================
# CITY PRICE ADJUSTMENT
# ==========================================================

city_factor = {

    "Mumbai": 1.90,
    "New Delhi": 1.70,
    "Bengaluru": 1.55,
    "Hyderabad": 1.40,
    "Pune": 1.45,
    "Chennai": 1.35,
    "Kolkata": 1.15,
    "Ahmedabad": 1.10,
    "Kochi": 1.10,

    "Visakhapatnam": 0.95,
    "Vijayawada": 0.90,
    "Guntur": 0.75,
    "Tirupati": 0.80,
    "Nellore": 0.70,

    "Mysuru": 0.90,
    "Coimbatore": 0.95,
    "Madurai": 0.75,
    "Jaipur": 0.90,

    "Warangal": 0.65,
    "Nizamabad": 0.60,
    "Karimnagar": 0.60,

    "Mangaluru": 0.90,
    "Hubballi": 0.65,

    "Nagpur": 0.80,
    "Nashik": 0.85,

    "Thiruvananthapuram": 0.85,
    "Kozhikode": 0.80,

    "Howrah": 0.85,
    "Surat": 1.00,
    "Vadodara": 0.90,
    "Jodhpur": 0.75,
    "Udaipur": 0.80,
    "Tiruchirappalli": 0.75
}


# ==========================================================
# HERO SECTION
# ==========================================================

st.markdown("""
<div class="hero">

<h1>🏠 PropertyPulse India</h1>

<p>
Smart Indian House Price Prediction
</p>

<p>
Find the estimated value of your dream home
using Artificial Intelligence.
</p>

</div>
""", unsafe_allow_html=True)


# ==========================================================
# INTRO
# ==========================================================

st.markdown(
    "### 🇮🇳 Welcome to PropertyPulse India"
)

st.write(
    "Enter your property details and discover "
    "an estimated market value, property score "
    "and monthly EMI."
)


# ==========================================================
# LOCATION
# ==========================================================

st.markdown(
    '<div class="section-title">📍 Choose Your Location</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

with col1:

    state = st.selectbox(
        "Indian State",
        list(india_locations.keys())
    )

with col2:

    city = st.selectbox(
        "City",
        india_locations[state]
    )


# ==========================================================
# PROPERTY DETAILS
# ==========================================================

st.markdown(
    '<div class="section-title">🏡 Property Details</div>',
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)

with col1:

    property_type = st.selectbox(
        "Property Type",
        [
            "Apartment",
            "Independent House",
            "Villa",
            "Builder Floor"
        ]
    )

with col2:

    bhk = st.selectbox(
        "BHK",
        [1, 2, 3, 4, 5, 6]
    )

with col3:

    bathrooms = st.selectbox(
        "Bathrooms",
        [1, 2, 3, 4, 5]
    )


col1, col2, col3 = st.columns(3)

with col1:

    area = st.number_input(
        "Built-up Area (sq.ft)",
        min_value=300,
        max_value=10000,
        value=1200,
        step=50
    )

with col2:

    floors = st.selectbox(
        "Number of Floors",
        [1, 2, 3, 4, 5]
    )

with col3:

    property_age = st.slider(
        "Property Age",
        0,
        50,
        5
    )


# ==========================================================
# EXTRA FEATURES
# ==========================================================

st.markdown(
    '<div class="section-title">✨ Property Features</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:

    parking = st.checkbox(
        "🚗 Parking"
    )

with col2:

    lift = st.checkbox(
        "🛗 Lift"
    )

with col3:

    security = st.checkbox(
        "🛡️ Security"
    )

with col4:

    furnished = st.checkbox(
        "🛋️ Furnished"
    )


# ==========================================================
# PREDICT BUTTON
# ==========================================================

st.markdown("---")

predict = st.button(
    "🔮 ESTIMATE MY HOME VALUE"
)


# ==========================================================
# PREDICTION
# ==========================================================

if predict:

    # ------------------------------------------------------
    # Convert Indian inputs to model features
    # ------------------------------------------------------

    bedrooms = bhk

    sqft_living = area

    sqft_lot = area * 2

    sqft_above = area

    sqft_basement = 0

    yr_built = 2026 - property_age

    yr_renovated = 0

    waterfront = 0

    view = 1

    condition = 4

    # ------------------------------------------------------
    # Input dataframe
    # ------------------------------------------------------

    input_data = pd.DataFrame({

        "bedrooms": [bedrooms],

        "bathrooms": [bathrooms],

        "sqft_living": [sqft_living],

        "sqft_lot": [sqft_lot],

        "floors": [floors],

        "waterfront": [waterfront],

        "view": [view],

        "condition": [condition],

        "sqft_above": [sqft_above],

        "sqft_basement": [sqft_basement],

        "yr_built": [yr_built],

        "yr_renovated": [yr_renovated]
    })


    # ------------------------------------------------------
    # ML prediction
    # ------------------------------------------------------

    prediction = model.predict(
        input_data
    )[0]


    # ------------------------------------------------------
    # Convert model output to INR
    # ------------------------------------------------------

    # Prototype conversion/calibration
    base_price = prediction * 83

    # Indian city adjustment
    factor = city_factor.get(
        city,
        1.0
    )

    indian_price = base_price * factor


    # ------------------------------------------------------
    # Feature adjustments
    # ------------------------------------------------------

    if parking:
        indian_price *= 1.04

    if lift:
        indian_price *= 1.03

    if security:
        indian_price *= 1.02

    if furnished:
        indian_price *= 1.05


    # ------------------------------------------------------
    # Property score
    # ------------------------------------------------------

    score = 5.0

    if parking:
        score += 0.8

    if lift:
        score += 0.5

    if security:
        score += 0.7

    if furnished:
        score += 0.6

    if area >= 1500:
        score += 0.7

    elif area >= 1000:
        score += 0.4

    score = min(score, 10)


    # ------------------------------------------------------
    # EMI calculation
    # ------------------------------------------------------

    loan_amount = indian_price * 0.80

    annual_interest = 8.5

    monthly_interest = (
        annual_interest / 12 / 100
    )

    months = 20 * 12

    emi = (
        loan_amount
        * monthly_interest
        * (1 + monthly_interest) ** months
        /
        (
            (1 + monthly_interest) ** months
            - 1
        )
    )


    # ======================================================
    # RESULT
    # ======================================================

    st.markdown("---")

    st.markdown(
        "## 🎉 Your Property Estimate"
    )

    st.markdown(
        f"""
        <div class="card">

        <p style="text-align:center;">
        📍 {city}, {state}
        </p>

        <div class="price">
        ₹ {indian_price:,.0f}
        </div>

        <p style="text-align:center;">
        Estimated Property Value
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )


    # ------------------------------------------------------
    # Convert to Lakh / Crore
    # ------------------------------------------------------

    if indian_price >= 1_00_00_000:

        crore = indian_price / 1_00_00_000

        readable_price = (
            f"₹ {crore:.2f} Crore"
        )

    else:

        lakh = indian_price / 1_00_000

        readable_price = (
            f"₹ {lakh:.2f} Lakh"
        )


    st.success(
        f"💰 Approximate Value: {readable_price}"
    )


    # ======================================================
    # RESULT CARDS
    # ======================================================

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "🏠 Property Type",
            property_type
        )

    with col2:

        st.metric(
            "🛏️ Configuration",
            f"{bhk} BHK"
        )

    with col3:

        st.metric(
            "📐 Area",
            f"{area:,} sq.ft"
        )


    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "⭐ Property Score",
            f"{score:.1f}/10"
        )

    with col2:

        st.metric(
            "🏦 Estimated EMI",
            f"₹ {emi:,.0f}"
        )

    with col3:

        st.metric(
            "💵 Loan Amount",
            f"₹ {loan_amount:,.0f}"
        )


    # ======================================================
    # PROPERTY ANALYSIS
    # ======================================================

    st.markdown(
        "## 📊 Property Analysis"
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            "### 🏡 Property Highlights"
        )

        st.write(
            f"✔️ {bhk} BHK {property_type}"
        )

        st.write(
            f"✔️ {area:,} sq.ft built-up area"
        )

        st.write(
            f"✔️ Located in {city}"
        )

        if parking:
            st.write("✔️ Parking available")

        if lift:
            st.write("✔️ Lift available")

        if security:
            st.write("✔️ Security available")

        if furnished:
            st.write("✔️ Furnished property")


    with col2:

        st.markdown(
            "### 💡 Buying Insight"
        )

        if score >= 8:

            st.success(
                "🌟 Excellent property profile!"
            )

        elif score >= 6:

            st.info(
                "👍 Good property profile."
            )

        else:

            st.warning(
                "⚠️ Consider comparing other properties."
            )

        st.write(
            "The estimate considers property "
            "features and selected city-level "
            "market adjustment."
        )


    # ======================================================
    # EMI INFORMATION
    # ======================================================

    st.markdown(
        "## 🏦 Home Loan Estimate"
    )

    st.info(
        f"""
        Estimated Property Value: ₹ {indian_price:,.0f}

        Estimated Loan (80%): ₹ {loan_amount:,.0f}

        Interest Rate: {annual_interest}%

        Loan Duration: 20 Years

        Approximate Monthly EMI: ₹ {emi:,.0f}
        """
    )


# ==========================================================
# FOOTER
# ==========================================================

st.markdown(
    """
    <div class="footer">

    🏠 GharMitra AI

    <br>

    Smart Property Insights for Indian Home Buyers

    <br><br>

    Built using Python • Machine Learning • Streamlit

    </div>
    """,
    unsafe_allow_html=True
)