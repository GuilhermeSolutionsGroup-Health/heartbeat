"""
FAKE SECRETS FOR TESTING ONLY

All credentials and keys in this file are fabricated and not associated
with any real accounts. They are provided solely to test secret scanners.
"""


# -----------------------------
# Slack-style tokens & secrets
# -----------------------------
SLACK_BOT_TOKEN = "xoxb-123456789012-234567890123-ABCDefGhIjKlMnOpQrStUvWx"
SLACK_USER_TOKEN = "xoxp-987654321098-876543210987-zyXwVuTsRqPoNmLkJiHgFeDc"
SLACK_APP_TOKEN = "xapp-1-A123B4567C-9876543210123-abcdef1234567890abcdef1234567890abcd"
SLACK_SIGNING_SECRET = "3f8c1b9e2d5a4f6c7e8b9a0d1c2e3f4"

# -----------------------------
# AWS-style credentials
# -----------------------------
AWS_ACCESS_KEY_ID = "AKIAIOSF4KEEXAMPLE123"
AWS_SECRET_ACCESS_KEY = "pY7uBq1xKZ3nL8eD9fW4mS2tV6rC0yH5oP1qR8b"
AWS_SESSION_TOKEN = (
    "FwoGZXIvYXdzEDQaDLx9MF9r4KExAMPm4CLLAa1p2v7w2Wg1x7lPZ0T/"
    "ZCZo0b1n7F6c8a9d0e1f2g3h4i5j6k7l8m9n0o1p2q3r4"
)

# -----------------------------
# GitHub-style token
# -----------------------------
GITHUB_PERSONAL_ACCESS_TOKEN = "ghp_yT7KxQ3Lw9sT0pN6aV4cB8zR2mF5jD1gH2k"

# -----------------------------
# Stripe-style secret keys
# -----------------------------
STRIPE_SECRET_KEY_LIVE = "sk_live_51NwG7YQ8t9Jp3Hk2R5uV1bL0mD6sF3xA7cE9qT1"
STRIPE_SECRET_KEY_TEST = "sk_test_51LkD3FQ7s2Ut9Pc4R8yN5eV0hJ3wZ6kB1nM9rS4"

# -----------------------------
# Google API key style
# -----------------------------
GOOGLE_MAPS_API_KEY = "AIzaSyD4yX9aBcDeFgHiJkLmNoPqRsTuVwXyZa1"

# -----------------------------
# Database URLs with passwords
# -----------------------------
POSTGRES_CONNECTION_STRING = (
    "postgresql://app_user:SuperSecretPassw0rd!@localhost:5432/app_database"
)

MYSQL_CONNECTION_STRING = (
    "mysql://root:Another$ecret123@127.0.0.1:3306/prod_db"
)

# -----------------------------
# Generic JWT / app secrets
# -----------------------------
JWT_SIGNING_SECRET = "a8f9c0e1d2b3a4c5f6e7d8c9b0a1f2e3d4c5b6a7f8e9d0c1b2a3f4"
INTERNAL_ENCRYPTION_KEY = "enc_9f8e7d6c5b4a3f2e1d0c9b8a7f6e5d4c3b2a1f0e9d8c7b6a5"

# -----------------------------
# Fake RSA private key (PEM)
# -----------------------------
FAKE_RSA_PRIVATE_KEY = """-----BEGIN PRIVATE KEY-----
MIIEvQIBADANBgkqhkiG9w0BAQEFAASCBr8wggabAgEAAoGBANq5wLk7iX4q0nbs
G2wq+g4dXcY0wMZFuKpCqvTj7vCJp5DyQyU5c3U5E7jvR9urW4BqKXjN9k0w9gq1
F4Y0q3mV8m0p1M+O8P9r3Kz4L5dKs7b3QrT1yC5mxyrczJ2wFf7I0p7H4bCq3bQr
n2q5cX2vX2u5cY9Z0fQk1mMvAgMBAAECgYB1F4X7x6I4t3vWjz2q8dF5tN7pY0jv
wP3lZ4w0t3VpB5eJ2q9wZ0z0s8h4q9cV8n7tK0b2v7aP2u5yL4x7p9iT7k0t5mV4
j6s3p7wP8n2s7yV4u5q8r1n4o6s2d9wL7b2u6l3t5f8e9x3w6c4l2r1v9m8n7b6c
KQJBAPd1B2m7q5v1z2k5u8o4n1c7v3m2d5f8h9j2l4k6p8o9i1u3y5t7r9w2s4x6
KQ1BAkEA3n4p7s5v2u8q3d1f7g9k3l5p8o2r4t6y8u1a3c5e7g9i2k4m6n8p0q2s
4u6w8y0a2c4e6g8i0k2m4o6q8s0u2w4y6
-----END PRIVATE KEY-----"""

# -----------------------------
# Helper to “use” the secrets
# -----------------------------
def debug_print_secrets() -> None:
    """
    Dummy function so linters or IDEs see these variables as "used".
    DO NOT CALL THIS IN REAL CODE.
    """
    print("Slack bot token:", SLACK_BOT_TOKEN)
    print("AWS access key:", AWS_ACCESS_KEY_ID)
    print("GitHub token:", GITHUB_PERSONAL_ACCESS_TOKEN)
    print("Stripe test key:", STRIPE_SECRET_KEY_TEST)
    print("Postgres URL:", POSTGRES_CONNECTION_STRING)
    print("Google API key:", GOOGLE_MAPS_API_KEY)


if __name__ == "__main__":
    # Intentionally call the function so scanners can see runtime usage too.
    debug_print_secrets()

