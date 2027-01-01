"""
Owner: Rudraksha Gaharwar
Purpose: Streamlit entry point providing layout and two-tab navigation (Risk Replay and Live Status Radar).
To do: Configure page layout, render navigation between Risk Replay and Live Status Radar tabs, and ensure app never imports training code.
Inputs: User selections in Streamlit UI.
Outputs: Rendered PRISM dashboard UI.
Depends on: app.risk_replay, app.status_radar
Done when: App launches cleanly on low-end laptops without requiring torch and navigates smoothly between both tabs.
"""
