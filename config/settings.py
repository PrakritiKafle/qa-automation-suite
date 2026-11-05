"""Central configuration. Override with environment variables if needed."""
import os


class Settings:
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com")
    TIMEOUT = int(os.getenv("TIMEOUT", "10"))
