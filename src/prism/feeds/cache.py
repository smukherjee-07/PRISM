"""
Owner: Rudraksha Gaharwar
Purpose: Persist status feed snapshots under data/snapshots/ (created at runtime) and provide cached fallback.
To do: Create data/snapshots/ at runtime when saving; write latest valid snapshot per provider; load last snapshot with from_cache=True when live fetch fails or times out.
Inputs: Provider name and parsed status records.
Outputs: Snapshot JSON files under data/snapshots/ (created at runtime) or loaded fallback records.
Depends on: Standard library only.
Done when: Failed fetches fall back to the last saved snapshot with from_cache=True, verified by tests/test_feeds.py.
"""
