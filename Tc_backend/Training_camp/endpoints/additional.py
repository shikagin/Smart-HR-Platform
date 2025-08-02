
from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, SQLModel, select
from typing import List

from schema.Users import User
from dbb import get_session
from authen import get_current_user

app = FastAPI()

# Models
class RHRequest(SQLModel, table=True):
    id: int
    applicant_id: int
    status: str  # "pending", "approved", "rejected"


# Submit RH Application

@app.post("/rh/apply/")
def apply_for_rh(applicant_id: int, session: Session = Depends(get_session)):
    # Check if the applicant already has a pending request
    existing_request = session.exec(
        select(RHRequest).where(RHRequest.applicant_id == applicant_id, RHRequest.status == "pending")
    ).first()
    if existing_request:
        raise HTTPException(
            status_code=400,
            detail="You already have a pending RH application."
        )

    # Add the request to the database
    new_request = RHRequest(applicant_id=applicant_id, status="pending")
    session.add(new_request)
    session.commit()
    session.refresh(new_request)
    return {"message": "Your application has been submitted successfully.", "application_id": new_request.id}


# View RH Application

@app.get("/rh/applications/", response_model=List[RHRequest])
def get_rh_applications(current_user: User = Depends(get_current_user), session: Session = Depends(get_session)):
    # Check if the requester is an admin
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Only admins can view RH applications."
        )

    # Fetch all pending RH applications
    applications = session.exec(
        select(RHRequest).where(RHRequest.status == "pending")
    ).all()
    return applications

# Approve/Reject RH Applications

@app.patch("/rh/applications/{application_id}")
def process_rh_application(
    application_id: int,
    approve: bool,
    current_user: User = Depends(get_current_user),  # Dependency to get the current logged-in user
    session: Session = Depends(get_session),  # Dependency to get the database session
):
    # Check if the requester is an admin
    if current_user.role != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Only admins can process RH applications."
        )

    # Find the RH application by ID
    application = session.get(RHRequest, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="RH application not found.")

    # Update the application's status and the applicant's role if approved
    if approve:
        application.status = "approved"

        # Update the applicant's role to 'rh' in the `info` table
        applicant = session.get(User, application.applicant_id)
        if not applicant:
            raise HTTPException(status_code=404, detail="Applicant not found.")
        
        applicant.role = "rh"
        session.add(applicant)  # Save changes to the applicant's role
    else:
        application.status = "rejected"

    # Save changes to the RHRequest table
    session.add(application)
    session.commit()

    # Return a success response
    return {"message": "Application processed successfully.", "status": application.status}
