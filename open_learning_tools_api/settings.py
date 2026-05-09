import os
from pathlib import Path


def _read_private_key() -> str:
    inline = os.getenv("OIDC_RSA_PRIVATE_KEY")
    if inline:
        return inline.replace("\\n", "\n")

    key_file = os.getenv("OIDC_RSA_PRIVATE_KEY_FILE")
    if key_file:
        return Path(key_file).read_text()

    headless_key_file = os.getenv("HEADLESS_JWT_PRIVATE_KEY_FILE")
    if headless_key_file:
        return Path(headless_key_file).read_text()

    return os.environ["HEADLESS_JWT_PRIVATE_KEY"].replace("\\n", "\n")


EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

ACCOUNT_EMAIL_VERIFICATION = "none"

OAUTH2_PROVIDER = {
    "OIDC_ENABLED": True,
    "OIDC_ISS_ENDPOINT": os.getenv("OIDC_ISSUER_URL", "http://olt.localhost"),
    "OIDC_RSA_PRIVATE_KEY": _read_private_key(),
    "OAUTH2_VALIDATOR_CLASS": "open_learning_tools_api.open_learning_tools.oauth_validators.OLTOAuth2Validator",
    "SCOPES": {
        "openid": "OpenID Connect scope",
        "profile": "User profile",
        "email": "User email address",
    },
    "ACCESS_TOKEN_EXPIRE_SECONDS": 3600,
    "REFRESH_TOKEN_EXPIRE_SECONDS": 60 * 60 * 24 * 14,
    "ROTATE_REFRESH_TOKEN": True,
}
