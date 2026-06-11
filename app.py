import streamlit as st

st.set_page_config(page_title="Reshore Rapid Deployer", layout="wide")

st.title("⚙️ Reshore Rapid Deployer")
st.subheader("Automated Manufacturing Cell Designer for High-Cost Regions")

st.markdown("""
Enter a product below and get a fast reshoring blueprint:
- Cell design (automation + footprint)
- Workforce requirements
- Cost comparison (onshore vs offshore)
- Time to first part
- Incentive strategy hints
""")

product = st.text_input("🧾 Product Name", placeholder="e.g. electric scooter, PCB assembly, metal brackets")

complexity = st.selectbox(
    "⚙️ Manufacturing Complexity",
    ["Low (simple assembly)", "Medium (multi-step assembly)", "High (precision / electronics / machining)"]
)

volume = st.selectbox(
    "📦 Estimated Production Volume",
    ["Low (<10k units/year)", "Medium (10k–100k)", "High (100k+)"]
)

region = st.selectbox(
    "🌍 Target Region Type",
    ["US / Canada", "EU / Western Europe", "UK / Ireland", "Other high-labor-cost region"]
)

if st.button("Generate Reshoring Plan 🚀"):

    if not product:
        st.warning("Please enter a product name to generate a plan.")
    else:

        st.divider()
        st.header(f"📦 Reshoring Blueprint: {product}")

        # CELL DESIGN
        st.subheader("🏭 Cell Design")
        if complexity.startswith("Low"):
            cell = "Single-station semi-automated cell with pick-to-light or collaborative robot assist."
        elif complexity.startswith("Medium"):
            cell = "Modular U-shaped cell with 2–4 collaborative robots, automated conveyors, and vision inspection."
        else:
            cell = "Fully integrated robotic line with machine vision QC, AGVs for material handling, and centralized MES control."

        st.write(f"**Recommended Setup:** {cell}")
        st.write("**Footprint Estimate:** 200–800 m² depending on automation depth")

        # WORKFORCE
        st.subheader("👷 Workforce Requirements")
        if complexity.startswith("Low"):
            workforce = "2–4 operators per shift + 1 technician for maintenance"
        elif complexity.startswith("Medium"):
            workforce = "1–2 operators per cell + 1 automation technician per 2–3 cells"
        else:
            workforce = "1 operator per line + dedicated controls engineer + maintenance team (shared)"

        st.write(workforce)

        # COST
        st.subheader("💰 Total Cost of Ownership (TCO) Comparison")

        st.write("""
- **Onshore (Automated):** Higher upfront CAPEX, lower logistics + inventory risk  
- **Offshore (Labor-heavy):** Lower CAPEX, but higher shipping, delays, quality variance  
""")

        if volume.startswith("Low"):
            st.info("👉 Onshore automation is typically more competitive due to logistics and setup flexibility.")
        elif volume.startswith("Medium"):
            st.info("👉 Break-even often achieved in 18–36 months with partial automation.")
        else:
            st.info("👉 Offshore may still win on pure unit cost unless tariffs/logistics are significant.")

        # TIME TO FIRST PART
        st.subheader("⏱️ Timeline to First Part")
        if complexity.startswith("Low"):
            timeline = "4–8 weeks (standard cell assembly + operator training)"
        elif complexity.startswith("Medium"):
            timeline = "8–16 weeks (robot integration + process tuning)"
        else:
            timeline = "16–30+ weeks (full automation commissioning + validation)"

        st.write(timeline)

        # INCENTIVES
        st.subheader("🏛️ Government Incentive Navigation Tips")

        st.write(f"""
For {region}:

- Look for **CAPEX grants for automation equipment**
- Explore **tax credits for reshoring / domestic production**
- Apply for **workforce training subsidies**
- Check **regional industrial development zones**
- Partner with local economic development agencies early
""")

        st.success("Blueprint generated successfully — ready for feasibility discussion or investor pitch use.")