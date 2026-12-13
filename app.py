import streamlit as st


def monthly_payment(principal, annual_interest_pct, loan_years):
    """Return the fixed monthly payment, excluding taxes."""
    months = loan_years * 12
    rate = annual_interest_pct / 100 / 12
    if rate == 0:
        return principal / months
    return principal * rate / (1 - (1 + rate) ** -months)


st.set_page_config(page_title="Rental Real Estate Calculator", layout="wide")

with st.sidebar:
    st.header("Property and loan")
    house_price = st.slider("House price ($)", 200_000, 2_000_000, 500_000, 5_000)
    monthly_rent = st.slider("Monthly rent ($)", 0, 10_000, 3_000, 50)
    down_payment = st.slider(
        "Down payment ($)", 0, 2_000_000, 100_000, 5_000,
        help="The down payment must be equal to or less than the house price.",
    )
    loan_years = st.slider("Loan term (years)", 1, 30, 30)
    annual_interest = st.slider("Annual interest (%)", 0.0, 10.0, 5.0, 0.01)
    monthly_taxes = st.slider("Monthly taxes ($)", 0, 1_000, 250, 10)

st.title("Rental Real Estate Calculator")
st.caption("Adjust the sliders to see your results update immediately.")

if down_payment > house_price:
    st.error("The down payment exceeds the house price. Lower it to see the results.")
    st.stop()

# Keep full precision in the calculations and round only for display.
principal = house_price - down_payment
down_payment_pct = 100 * down_payment / house_price
rent_to_value = 100 * monthly_rent / house_price
mortgage = monthly_payment(principal, annual_interest, loan_years)
annual_rent = monthly_rent * 12
annual_profit = annual_rent - (mortgage + monthly_taxes) * 12

st.subheader("Rental results")
rent_col, mortgage_col, profit_col = st.columns(3)
rent_col.metric("Annual gross rental", f"${annual_rent:,.2f}")
mortgage_col.metric("Monthly mortgage", f"${mortgage:,.2f}")
profit_col.metric("Annual profit", f"${annual_profit:,.2f}")

if round(annual_profit, 2) > 0:
    st.success("Positive cash flow. Rent covers the mortgage and taxes.")
elif round(annual_profit, 2) < 0:
    st.warning(f"Annual shortfall of ${abs(annual_profit):,.2f} after mortgage and taxes.")
else:
    st.info("Break-even. Rent covers the mortgage and taxes exactly to the nearest cent.")

st.subheader("Property and loan summary")
price_col, payment_col, principal_col, ratio_col = st.columns(4)
price_col.metric("House price", f"${house_price:,.0f}")
payment_col.metric("Down payment", f"${down_payment:,.0f}", help=f"{down_payment_pct:.1f}% of the house price.")
payment_col.caption(f"{down_payment_pct:.1f}% of the house price")
principal_col.metric("Loan principal", f"${principal:,.0f}")
ratio_col.metric("Monthly rent-to-value", f"{rent_to_value:.2f}%")

with st.expander("How is annual profit calculated?"):
    st.write(
        f"Annual rent of ${annual_rent:,.2f} minus 12 months of mortgage payments "
        f"and taxes (${mortgage + monthly_taxes:,.2f} per month) gives "
        f"${annual_profit:,.2f} in annual profit."
    )