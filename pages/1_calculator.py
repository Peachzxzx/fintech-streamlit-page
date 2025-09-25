import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date, timedelta

# Page config
st.set_page_config(page_title="Savings Goal Calculator", page_icon="💰", layout="wide")

# Title and description
st.title("💰 Savings Goal Calculator")
st.write("Plan your savings journey and visualize how to reach your financial goals!")

# Create two columns for input
col1, col2 = st.columns(2)

with col1:
    # Get user inputs
    target_amount = st.number_input(
        "Target Savings Amount ($)", min_value=100, value=10000, step=100
    )

    initial_savings = st.number_input(
        "Initial Savings ($)", min_value=0, value=0, step=100
    )

    time_period = st.number_input("Time Period (months)", min_value=1, value=12, step=1)

with col2:
    # Calculate required monthly savings
    amount_needed = target_amount - initial_savings
    monthly_savings = amount_needed / time_period

    # Display results in metrics
    st.metric("Required Monthly Savings", f"${monthly_savings:,.2f}")
    st.metric("Total Amount to Save", f"${amount_needed:,.2f}")

    # Add interest rate input for projection
    interest_rate = st.number_input(
        "Annual Interest Rate (%)", min_value=0.0, max_value=20.0, value=2.0, step=0.1
    )


# Create projection data
def calculate_savings_projection(initial, monthly, months, annual_rate):
    monthly_rate = annual_rate / 100 / 12
    projection = []
    current_savings = initial
    start_date = date.today()

    for month in range(months + 1):
        current_date = start_date + timedelta(days=month * 30)
        interest = current_savings * monthly_rate
        current_savings += monthly + interest

        projection.append(
            {
                "Month": current_date,
                "Savings": current_savings,
                "Interest Earned": interest,
                "Monthly Contribution": monthly if month > 0 else 0,
            }
        )

    return pd.DataFrame(projection)


# Calculate and display projection
projection_df = calculate_savings_projection(
    initial_savings, monthly_savings, time_period, interest_rate
)

# Create charts
st.subheader("Savings Projection Over Time")

# Line chart for savings growth
fig_savings = px.line(
    projection_df, x="Month", y="Savings", title="Projected Savings Growth"
)
fig_savings.add_hline(
    y=target_amount,
    line_dash="dash",
    annotation_text="Target Amount",
    line_color="green",
)
st.plotly_chart(fig_savings, use_container_width=True)

# Create two columns for additional insights
col1, col2 = st.columns(2)

with col1:
    # Bar chart for monthly contribution vs interest
    monthly_comparison = pd.DataFrame(
        {
            "Component": ["Monthly Contribution", "Monthly Interest"],
            "Amount": [monthly_savings, projection_df["Interest Earned"].mean()],
        }
    )

    fig_monthly = px.bar(
        monthly_comparison, x="Component", y="Amount", title="Monthly Savings Breakdown"
    )
    st.plotly_chart(fig_monthly, use_container_width=True)

with col2:
    # Display summary statistics
    total_interest = projection_df["Interest Earned"].sum()
    final_balance = projection_df["Savings"].iloc[-1]

    st.subheader("Summary")
    st.write(f"• Initial Investment: ${initial_savings:,.2f}")
    st.write(f"• Total Contributions: ${monthly_savings * time_period:,.2f}")
    st.write(f"• Total Interest Earned: ${total_interest:,.2f}")
    st.write(f"• Final Balance: ${final_balance:,.2f}")

# Show detailed projection table
st.subheader("Monthly Projection Details")
st.dataframe(
    projection_df.style.format(
        {
            "Savings": "${:,.2f}",
            "Interest Earned": "${:,.2f}",
            "Monthly Contribution": "${:,.2f}",
        }
    ),
    use_container_width=True,
)
