"""
Owner: Subhradip Roy
Purpose: Test status feed fetchers and cache fallback with mocked HTTP/feed responses.
To do: Mock valid responses, timeouts, malformed feeds, and missing network access; verify normalized keys and cached snapshot fallback with from_cache=True.
Inputs: Mocked responses matching AWS, GCP, GitHub, Cloudflare formats and temporary cache directories.
Outputs: Pytest pass/fail results.
Depends on: prism.feeds.aws, prism.feeds.gcp, prism.feeds.github, prism.feeds.cloudflare, prism.feeds.cache
Done when: All four providers handle success, timeout, malformed payloads, and cache fallback cleanly without live network calls.
"""
