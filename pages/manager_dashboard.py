total_team_sales
team_average
top_performer
bottom_performer

fig=px.bar(
team_df,
x="Employee",
y="Sales"
)

team_df.sort_values(
"Sales",
ascending=False
)


1. Rahul
2. Priya
3. John
4. Alex