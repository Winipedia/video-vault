"""Security module.

This module contains functions to encrypt and decrypt data.
"""

from base64 import b64encode

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from winiutils.core.security.keyring import get_or_create_aes_gcm

from video_vault.core.core.consts import APP_NAME, AUTHOR


def get_app_key_as_str() -> str:
    """Get the key as a string."""
    _, key = get_or_create_aes_gcm(APP_NAME, AUTHOR)
    return b64encode(key).decode("ascii")


def get_or_create_app_aes_gcm() -> AESGCM:
    """Get the app secret using keyring.

    If it does not exist, create it with a AESGCM.
    """
    return get_or_create_aes_gcm(APP_NAME, AUTHOR)[0]
