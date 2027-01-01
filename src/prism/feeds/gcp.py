"""
Owner: Rudraksha Gaharwar
Purpose: Fetch and parse Google Cloud public status feed with timeout and error handling.
To do: Retrieve Google Cloud status feed (JSON/RSS/Atom), parse entries, handle timeouts/errors cleanly, and return dicts with keys matching samples/status_sample.json (provider, status, title, published_at, link, fetched_at, from_cache).
Inputs: Google Cloud public status endpoint URL and request timeout.
Outputs: List of normalized status records matching samples/status_sample.json.
Depends on: prism.feeds.cache
Done when: Live fetch succeeds or falls back cleanly via cache, verified by mocked tests in tests/test_feeds.py.
"""
