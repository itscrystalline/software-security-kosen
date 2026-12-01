"""Week 5 student work: HTML-encode the text sinks and enforce the session plus a CSRF token."""

import hmac
from html import escape

LAB_SESSION = "abc123"


def render_name(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    # Escape &, <, >, ", ' so the value can never open a tag or an attribute.
    return escape(value, quote=True)


def render_comment(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return escape(value, quote=True)


def allow_post(session_cookie: str | None, submitted_token: str, expected_token: str) -> bool:
    """Accept a comment only for the lab session with the matching secret token."""
    if session_cookie != LAB_SESSION:
        return False
    # An empty expected token must never be satisfied by an empty submission.
    if not submitted_token or not expected_token:
        return False
    # Constant-time comparison: no early exit on the first differing character.
    return hmac.compare_digest(submitted_token, expected_token)
