terraform {
  required_version = ">= 1.9.0"

  encryption {
    key_provider "aws_kms" "primary" {
      kms_key_id = "alias/opentofu-state-prod"
      region     = "us-east-1"
      key_spec   = "AES_256"
    }

    method "aes_gcm" "state_cipher" {
      keys = key_provider.aws_kms.primary
    }

    state {
      method   = method.aes_gcm.state_cipher
      enforced = true
    }

    plan {
      method   = method.aes_gcm.state_cipher
      enforced = true
    }
  }
}
