import pathlib
from src.tofu_guard import verify_tofu_encryption


def test_opentofu_encryption_policy_passes():
    hcl = pathlib.Path("encryption.tofu").read_text()
    assert verify_tofu_encryption(hcl) == []
