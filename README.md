# OpenTofu State Encryption & Drift Governance Studio

> Configure OpenTofu v1.9+ native client-side AES-GCM state and plan file encryption with AWS KMS, GCP KMS, OpenBao, or PBKDF2, zero-downtime key rotation, and safe plan-review CI/CD pipelines.

- **Live Interactive Studio**: https://talaripradeep.info/tools/opentofu-state-encryption/
- **Production Study Guide**: https://talaripradeep.info/tools/opentofu-state-encryption/learn.html
- **Visual Flow Workspace**: https://talaripradeep.info/studios/flow/?studio=opentofu-state-encryption
- **Portfolio Hub (360 Studios)**: https://talaripradeep.info/studios/

## Quickstart & Local Verification

```bash
git clone https://github.com/Pradeeptalari14/tp-opentofu-state-encryption.git
cd tp-opentofu-state-encryption
python3 -m pip install pytest
PYTHONPATH=. pytest -v
```

## Security & Governance
- 100% SHA-pinned GitHub Actions CI (`persist-credentials: false`, least-privilege `contents: read`, job timeouts)
- Dependabot alerts & automated security updates enabled
- Real-time telemetry & interactive sandbox available in the live studio above
