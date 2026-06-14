promotion_targets = {
"Sales Trainee":20,
"Sales Representative":50,
"Senior Sales Representative":80,
"Team Leader":400,
"Area Sales Manager":1000,
"Regional Sales Manager":2000
}

target=
promotion_targets[role]

progress=
(total_sales/target)*100

st.metric(
"Promotion Progress",
f"{progress:.1f}%"
)

if total_sales>=target:
    st.success(
    "Eligible For Promotion"
    )

else:
    st.warning(
    f"{target-total_sales} more sales needed"
    )

if total_sales >= target:
    st.balloons()
    st.success("🎉 Congratulations! Promotion Target Achieved!")

else:
    remaining = target - total_sales
    st.warning(f"{remaining} more sales needed to reach promotion eligibility.")