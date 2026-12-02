"""module."""

from base64 import b64encode

from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from pytest_mock import MockerFixture

from video_vault.core.core import security as security_module
from video_vault.core.core.consts import APP_NAME, AUTHOR
from video_vault.core.core.security import get_app_key_as_str, get_or_create_app_aes_gcm


def test_get_app_key_as_str(mocker: MockerFixture) -> None:
    """Test func for get_app_key_as_str."""
    mock_get_or_create_aes_gcm = mocker.patch(
        security_module.__name__ + ".get_or_create_aes_gcm",
    )

    key = b"test_key_bytes"
    mock_get_or_create_aes_gcm.return_value = (mocker.Mock(spec=AESGCM), key)

    result = get_app_key_as_str()

    mock_get_or_create_aes_gcm.assert_called_once_with(APP_NAME, AUTHOR)
    assert result == b64encode(key).decode("ascii")


def test_get_or_create_app_aes_gcm(mocker: MockerFixture) -> None:
    """Test func for get_or_create_app_aes_gcm."""
    # Mock the winiutils function
    mock_get_or_create_aes_gcm = mocker.patch(
        security_module.__name__ + ".get_or_create_aes_gcm",
    )
    mock_aes_gcm = mocker.Mock(spec=AESGCM)
    # Return a tuple since the code accesses [0]
    mock_get_or_create_aes_gcm.return_value = (mock_aes_gcm, "mock_key")

    # Test the function
    result = get_or_create_app_aes_gcm()

    # Verify it calls the utility function with correct parameters
    mock_get_or_create_aes_gcm.assert_called_once_with(APP_NAME, AUTHOR)

    # Verify it returns the AESGCM instance
    assert result is mock_aes_gcm, "Should return the AESGCM instance"
