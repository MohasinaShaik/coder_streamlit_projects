import streamlit as st

#
#  Streamlit app title
st.title("🏠 Home Loan Interest Calculator")

# Description/About
st.write("""
This is a simple home loan calculator to compute:
- Your Monthly EMI (Equal Monthly Installment).
- The total interest amount to be paid.
""")

# Input Fields
loan_amount = st.number_input("Enter Loan Amount (₹)", min_value=0.0, format="%.2f")
loan_tenure = st.number_input("Enter Loan Tenure (Years)", min_value=0, step=1)
interest_rate = st.number_input("Enter Annual Interest Rate (%)", min_value=0.0, format="%.2f")

# Calculate button
if st.button("Calculate"):
    # Validating Inputs
    if loan_amount > 0 and loan_tenure > 0 and interest_rate > 0:
        # Calculating Monthly Interest Rate
        monthly_rate = (interest_rate / 100) / 12

        # Total Number of Monthly Payments
        total_months = loan_tenure * 12

        # EMI Formula
        # EMI = [P x R x (1+R)^N] / [(1+R)^N - 1]
        numerator = loan_amount * monthly_rate * (1 + monthly_rate) ** total_months
        denominator = (1 + monthly_rate) ** total_months - 1
        emi = numerator / denominator

        # Total Payment
        total_payment = emi * total_months

        # Total Interest
        total_interest = total_payment - loan_amount

        # Results
        st.write("### Loan Calculation Results")
        st.write(f"**Loan Amount:** ₹{loan_amount:,.2f}")
        st.write(f"**Tenure:** {loan_tenure} years ({total_months} months)")
        st.write(f"**Annual Interest Rate:** {interest_rate}%")
        st.write(f"**Monthly EMI:** ₹{emi:,.2f}")
        st.write(f"**Total Interest Payable:** ₹{total_interest:,.2f}")
        st.write(f"**Total Payment (Principal + Interest):** ₹{total_payment:,.2f}")
    else:
        st.error("Please enter valid positive values for all inputs.")

# Footer
st.write("---")
st.caption("Author: [Mohasina Shaik] | Powered by Streamlit")