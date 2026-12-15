"""Student task: authenticate tokens and authorize each object. Sandbox only."""


import jwt


def decode_identity(token: str, secret: str, audience: str) -> str:
    """Return the authenticated subject or raise jwt.InvalidTokenError.

    Use PyJWT verification with HS256 as the only allowed algorithm, the supplied
    secret/audience, and required sub, exp and aud claims. Do not read claims with
    signature verification disabled. Never accept an unsigned token.
    """
    data = jwt.decode(
        token,
        secret,
        algorithms=["HS256"],
        audience=audience,
        options={"require": ["sub", "exp", "aud"]},
    )
    sub = data.get("sub")
    if not isinstance(sub, str) or not sub:
        raise jwt.InvalidTokenError("subject required")
    return sub


def owns_order(user: str, order: dict) -> bool:
    """Return True only when the authenticated user owns this order."""
    return isinstance(user, str) and bool(user) and order.get("owner") == user
