import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="School Dashboard Sample", layout="wide")
st.title("School Dashboard - Sample")
st.write("Fees, performance, na attendance mahali pamoja. Data hii ni ya sample tu.")

# Sample data - classes
data = pd.DataFrame({
    "Class": ["Grade 7", "Grade 8", "Grade 9", "Form 2", "Form 3", "Form 4"],
    "Students": [48, 45, 42, 50, 46, 44],
    "Fees_Expected": [480000, 450000, 420000, 600000, 552000, 528000],
    "Fees_Paid": [390000, 410000, 300000, 520000, 430000, 500000],
    "Mean_Score": [62, 68, 58, 71, 66, 74],
    "Attendance_Rate": [91, 94, 88, 95, 92, 96],
})
data["Fees_Balance"] = data["Fees_Expected"] - data["Fees_Paid"]
data["Fees_Percent"] = (data["Fees_Paid"] / data["Fees_Expected"] * 100).round(1)

# KPIs juu
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Students", int(data["Students"].sum()))
col2.metric("Fees Collected", f"KES {data['Fees_Paid'].sum():,}")
col3.metric("Fees Balance", f"KES {data['Fees_Balance'].sum():,}")
col4.metric("Average Mean Score", f"{data['Mean_Score'].mean():.1f}")

st.divider()

# Fees chart
st.subheader("1. Fees Collection by Class")
fig1 = px.bar(data, x="Class", y="Fees_Percent", text="Fees_Percent",
              labels={"Fees_Percent": "Fees Paid (%)"})
fig1.update_traces(texttemplate="%{text}%", textposition="outside")
st.plotly_chart(fig1, use_container_width=True)
st.info("Finding: Grade 9 iko nyuma zaidi kwa fees (71.4%). Hapo ndio follow-up inahitajika kwanza.")

# Performance chart
st.subheader("2. Performance by Class")
fig2 = px.bar(data, x="Class", y="Mean_Score", text="Mean_Score",
              labels={"Mean_Score": "Mean Score"})
fig2.update_traces(textposition="outside")
st.plotly_chart(fig2, use_container_width=True)
st.info("Finding: Form 4 iko juu (74), Grade 9 iko chini (58). Grade 9 inahitaji support zaidi.")

# Attendance chart
st.subheader("3. Attendance by Class")
fig3 = px.line(data, x="Class", y="Attendance_Rate", markers=True, text="Attendance_Rate",
               labels={"Attendance_Rate": "Attendance (%)"})
fig3.update_traces(texttemplate="%{text}%", textposition="top center")
st.plotly_chart(fig3, use_container_width=True)
st.info("Finding: Attendance iko juu Form 4 (96%), chini Grade 9 (88%).")

st.divider()
st.subheader("Summary Table")
st.dataframe(data, use_container_width=True)