"""CSC AI Assistant: offline-first toolkit for digital service counters."""

__version__ = "0.1.0"

from .letters import grievance_draft, rti_draft
from .services import checklist_text, get_service, list_services
from .specs import check_dimensions, check_image_file

__all__ = [
    "__version__",
    "check_dimensions",
    "check_image_file",
    "checklist_text",
    "get_service",
    "grievance_draft",
    "list_services",
    "rti_draft",
]
