"""OpenTofu State & Plan Encryption Policy Guardrail."""


def verify_tofu_encryption(hcl: str) -> list[str]:
    issues = []
    if "encryption {" not in hcl:
        issues.append("Missing OpenTofu encryption block")
    if "aes_gcm" not in hcl:
        issues.append("AES-GCM encryption method not configured")
    if hcl.count("enforced = true") < 2:
        issues.append("Both state and plan blocks must set enforced = true")
    if "-auto-approve" in hcl:
        issues.append("Unsafe auto-approve flag detected")
    return issues
