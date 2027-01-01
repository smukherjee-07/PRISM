"""
Owner: Rudraksha Gaharwar
Purpose: Live Status Radar tab displaying cloud provider status, history charts, and cached data notice.
To do: Display normalized status records for AWS, Google Cloud, GitHub, and Cloudflare; plot status history; show a clear notice whenever from_cache is True.
OPEN: Plotly or Altair for charts.
Inputs: Live/cached status records from prism.feeds (or samples/status_sample.json for mock preview).
Outputs: Streamlit Live Status Radar tab view.
Depends on: prism.feeds.aws, prism.feeds.gcp, prism.feeds.github, prism.feeds.cloudflare, prism.feeds.cache
Done when: Tab displays all four providers, history charts, and a visible cached-data banner on fallback.
"""
