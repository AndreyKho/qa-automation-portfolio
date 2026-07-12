import os
from dataclasses import dataclass
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).parent.parent
load_dotenv(PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    kanboard_url: str
    kanboard_api_url: str
    kanboard_user: str
    kanboard_token: str
    kanboard_admin_user: str
    kanboard_admin_password: str
    the_internet_url: str
    petstore_url: str
    petstore_api_url: str

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            kanboard_url=os.environ["KANBOARD_URL"],
            kanboard_api_url=os.environ["KANBOARD_API_URL"],
            kanboard_user=os.environ["KANBOARD_USER"],
            kanboard_token=os.environ["KANBOARD_TOKEN"],
            kanboard_admin_user=os.environ["KANBOARD_ADMIN_USER"],
            kanboard_admin_password=os.environ["KANBOARD_ADMIN_PASSWORD"],
            the_internet_url=os.environ["THE_INTERNET_URL"],
            petstore_url=os.environ["PETSTORE_URL"],
            petstore_api_url=os.environ["PETSTORE_API_URL"],
        )


settings = Settings.from_env()
