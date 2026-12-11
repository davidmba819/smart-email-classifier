from google_auth_oauthlib.flow import Flow
from src.config import settings

def create_oauth_flow(state: str | None = None):
    flow = Flow.from_client_secrets_file(
        client_secrets_file=str(settings.GOOGLE_CLIENT_SECRETS_FILE),
        scopes=settings.GOOGLE_SCOPES,
        redirect_uri=settings.GOOGLE_REDIRECT_URI,
        state=state,
    )

    return flow


# Generate the google authorization URL for user consent
def generate_authorization_url():
    flow = create_oauth_flow()

    authorization_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true",
        prompt="consent",
    )

    return authorization_url, state


