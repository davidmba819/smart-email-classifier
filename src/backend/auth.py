from fastapi import APIRouter, Depends, HTTPException, status
from src.gmail.authentication import generate_authorization_url

router = APIRouter(
    prefix="/auth/google",
    tags=["Google Authentication"],
)

@router.get("/login")
def google_login():
    """
    Endpoint to initiate Google OAuth2 login.
    Returns a URL to redirect the user for Google authentication.
    """

    authorization_url, state = generate_authorization_url()
    return {
        "authorization_url" : authorization_url,
        "state" : state, 
    }