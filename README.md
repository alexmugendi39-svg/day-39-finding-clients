# Day 39 - Finding Data Clients

Phase II Track B: Data Analyst  
Week 8: Launch Your Data Analysis Service  
Day 39 of 40

## What I Built
Today I started finding my first data clients. Instead of sending a generic message, I built a sample school dashboard first so I have something real to show.

As a teacher, schools are a strong first target for me because I understand fees, performance, and attendance from inside.

## Sample School Dashboard
A Streamlit dashboard showing three things in one place:
1. Fees collection by class
2. Performance (mean score) by class
3. Attendance by class

Sample finding: Grade 9 was lowest in fees (71.4%), mean score (58), and attendance (88%).

## What Is Inside
- `app.py` - Streamlit sample school dashboard
- `OUTREACH.md` - My 5 targets, outreach message, and weekly outreach system
- `README.md` - This file

## How To Run
```powershell
pip install streamlit pandas plotly
streamlit run app.py