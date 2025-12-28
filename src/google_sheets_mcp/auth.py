"""Google authentication helpers."""

from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google.oauth2.service_account import Credentials as ServiceAccountCredentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Google Sheets API scopes
SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]

# Configuration paths
CONFIG_DIR = Path.home() / ".config" / "google-sheets-mcp"
TOKEN_PATH = CONFIG_DIR / "token.json"
CREDENTIALS_PATH = CONFIG_DIR / "credentials.json"
SERVICE_ACCOUNT_PATH = CONFIG_DIR / "service_account.json"


def get_credentials() -> Credentials | ServiceAccountCredentials | None:
    """Get valid Google credentials using OAuth2 or service account."""
    creds = None

    # Try service account first
    if SERVICE_ACCOUNT_PATH.exists():
        creds = ServiceAccountCredentials.from_service_account_file(
            str(SERVICE_ACCOUNT_PATH), scopes=SCOPES
        )
        return creds

    # Try OAuth2 flow
    if TOKEN_PATH.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        elif CREDENTIALS_PATH.exists():
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_PATH), SCOPES)
            creds = flow.run_local_server(port=0)
        else:
            return None

        # Save credentials for next run
        CONFIG_DIR.mkdir(parents=True, exist_ok=True)
        with open(TOKEN_PATH, "w") as token:
            token.write(creds.to_json())

    return creds


def get_sheets_service():
    """Build and return Google Sheets API service."""
    creds = get_credentials()
    if not creds:
        raise ValueError(
            "No credentials found. Please set up authentication by placing "
            f"'credentials.json' or 'service_account.json' in {CONFIG_DIR}"
        )
    return build("sheets", "v4", credentials=creds)
