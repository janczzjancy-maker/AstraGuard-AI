
from fastapi import APIRouter, HTTPException
from fastapi.responses import Response

from backend.services.incident_store import get_all_incidents
from backend.services.report_generator import generate_pdf_report

router = APIRouter()


@router.get("/latest")
def download_latest_report():

    incidents = get_all_incidents()

    if not incidents:
        raise HTTPException(
            status_code=404,
            detail="No incidents available"
        )

    # Get the latest incident
    latest_incident = incidents[0]

    # Generate PDF report
    pdf_file = generate_pdf_report(latest_incident)

    return Response(
        content=pdf_file,
        media_type="application/pdf",
        headers={
            "Content-Disposition": "attachment; filename=AstraGuard_Incident_Report.pdf"
        }
    )
