import streamlit as st

st.set_page_config(page_title="Advanced Fix-Up Estimator", page_icon="🏗️", layout="centered")

st.title("🏗️ Advanced Remodel Cost Estimator")
st.caption("Granular Portfolio Cost Engine (25 Properties Data-Paired)")

# --- SECTION 1: SQUARE FOOTAGE & LAYOUT ---
st.subheader("1. Layout & Square Footage Split")
col1, col2 = st.columns(2)

with col1:
    main_sqft = st.number_input("Above-Grade (Main/Upper) Sq Ft", min_value=0, max_value=5000, value=1200, step=50)
    year_built = st.number_input("Year Built", min_value=1900, max_value=2026, value=1965, step=1)

with col2:
    basement_sqft = st.number_input("Below-Grade (Finished Basement) Sq Ft", min_value=0, max_value=3000, value=600, step=50)
    prop_style = st.selectbox("Property Style", ["Ranch", "Townhouse", "Condo", "2-Story", "Tri-Level", "Bi-Level"])

overall_level = st.select_slider(
    "General Cosmetic Finish Level",
    options=["Level 1: Basic Touch-Up", "Level 2: Standard Flip", "Level 3: Premium Remodel"],
    value="Level 2: Standard Flip"
)

# Base Rate Calculations (Above-grade vs Below-grade)
base_rates_main = {"Level 1: Basic Touch-Up": 14.00, "Level 2: Standard Flip": 32.00, "Level 3: Premium Remodel": 58.00}
base_rates_base = {"Level 1: Basic Touch-Up": 8.00, "Level 2: Standard Flip": 18.00, "Level 3: Premium Remodel": 32.00}

base_cost = (main_sqft * base_rates_main[overall_level]) + (basement_sqft * base_rates_base[overall_level])

# --- SECTION 2: KITCHEN & BATHROOMS ---
st.subheader("2. Kitchen & Bathroom Tile Scope")
col_k, col_b = st.columns(2)

with col_k:
    kitchen_scope = st.selectbox(
        "Kitchen Remodel Level",
        ["None / Touch-Up ($0)", "Countertops & Backsplash Only (~$3,500)", "Full Cabinets + Slabs (~$8,500)", "Custom Layout / High-End (~$12,500)"]
    )

with col_b:
    baths_tiled = st.number_input("Number of Baths Needing Tile Surrounds (Duron/JM)", min_value=0, max_value=5, value=2, step=1)

kitchen_costs = {
    "None / Touch-Up ($0)": 0,
    "Countertops & Backsplash Only (~$3,500)": 3500,
    "Full Cabinets + Slabs (~$8,500)": 8500,
    "Custom Layout / High-End (~$12,500)": 12500
}
kitchen_cost = kitchen_costs[kitchen_scope]
tile_cost = baths_tiled * 1500  # $1,500 per bath tile package

# --- SECTION 3: HVAC & MECHANICALS ---
st.subheader("3. HVAC & Mechanical Systems")
hvac_choice = st.radio(
    "HVAC Work Required (Weather Changers / Infinity)",
    ["None / Service Tune-Up (~$300)", "Furnace Replacement Only (~$3,500)", "AC Unit Addition / Replacement Only (~$4,500)", "Complete System: Furnace + Central AC (~$7,500)"],
    index=3
)

hvac_costs = {
    "None / Service Tune-Up (~$300)": 300,
    "Furnace Replacement Only (~$3,500)": 3500,
    "AC Unit Addition / Replacement Only (~$4,500)": 4500,
    "Complete System: Furnace + Central AC (~$7,500)": 7500
}
hvac_cost = hvac_costs[hvac_choice]

# --- SECTION 4: WINDOWS & EXTERIOR ---
st.subheader("4. Windows, Doors & Glass (USBS)")
window_choice = st.radio(
    "Window Package Scope",
    ["None / Clean Only ($0)", "Glass Repairs / Lobo Glass (~$500)", "Partial Window Package (3-5 Windows) (~$2,500)", "Full House Window Package - USBS (~$5,200)"],
    index=2
)

window_costs = {
    "None / Clean Only ($0)": 0,
    "Glass Repairs / Lobo Glass (~$500)": 500,
    "Partial Window Package (3-5 Windows) (~$2,500)": 2500,
    "Full House Window Package - USBS (~$5,200)": 5200
}
window_cost = window_costs[window_choice]

# --- SECTION 5: INFRASTRUCTURE TRIGGERS ---
st.subheader("5. Heavy Infrastructure Triggers")
is_pre_1970 = year_built < 1970
if is_pre_1970:
    st.info("ℹ️ **Pre-1970 Property:** Auto-checked recommended infrastructure options below.")

c1, c2 = st.columns(2)
with c1:
    need_sewer = st.checkbox("Main Sewer Line Replacement (~$11,400)", value=(is_pre_1970 and overall_level == "Level 3: Premium Remodel"))
    need_roof = st.checkbox("Full Roof Replacement & Gutters (~$11,000)")
    need_concrete = st.checkbox("Concrete Flatwork / Driveway (~$7,500)")

with c2:
    need_electrical = st.checkbox("Full Rewire / Panel Upgrade (~$8,500)", value=(is_pre_1970 and overall_level == "Level 3: Premium Remodel"))
    need_abatement = st.checkbox("Asbestos / Lead Abatement (~$3,500)", value=is_pre_1970)
    need_garage = st.checkbox("Garage Door & Opener Replacement (~$1,800)")

infra_cost = 0
if need_sewer: infra_cost += 11400
if need_roof: infra_cost += 11000
if need_concrete: infra_cost += 7500
if need_electrical: infra_cost += 8500
if need_abatement: infra_cost += 3500
if need_garage: infra_cost += 1800

# --- TOTAL CALCULATION ---
total_sqft = main_sqft + basement_sqft
total_estimate = base_cost + kitchen_cost + tile_cost + hvac_cost + window_cost + infra_cost
low_estimate = total_estimate * 0.93
high_estimate = total_estimate * 1.07

effective_psf = total_estimate / total_sqft if total_sqft > 0 else 0

# --- OUTPUT DASHBOARD ---
st.divider()
st.metric("Estimated Total Renovation Cost", f"${total_estimate:,.0f}", delta=f"${effective_psf:.2f} / total sq ft")
st.write(f"**Target Budget Range:** ${low_estimate:,.0f} — ${high_estimate:,.0f}")

st.divider()
st.subheader("Line-Item Cost Breakdown")
st.json({
    "Baseline Finishes (Above + Below SqFt)": f"${base_cost:,.0f}",
    "Kitchen Scope": f"${kitchen_cost:,.0f}",
    "Bathroom Tile Work": f"${tile_cost:,.0f}",
    "HVAC System": f"${hvac_cost:,.0f}",
    "Windows & Glass": f"${window_cost:,.0f}",
    "Heavy Infrastructure Add-Ons": f"${infra_cost:,.0f}"
})