def get_demo_case():
    suspects = [
        {"id": "S1", "name": "Alex Morgan", "role": "Security guard",
         "description": "Responsible for monitoring the museum security desk."},
        {"id": "S2", "name": "Sarah Reed", "role": "Museum curator",
         "description": "Managed the private exhibition and visitor access list."},
        {"id": "S3", "name": "Daniel Brooks", "role": "Visitor",
         "description": "Attended the exhibition as an invited guest."},
        {"id": "S4", "name": "Michael Chen", "role": "Maintenance technician",
         "description": "Had authorized maintenance access to selected rooms."},
    ]
    evidence = [
        {"id": "E1", "title": "Security desk log", "type": "Access log",
         "description": "The security desk log records Alex entering the control room at 7:35 PM.",
         "source": "Museum access system", "related": ["Alex Morgan", "Security Control Room"]},
        {"id": "E2", "title": "Maintenance work order", "type": "Document",
         "description": "A maintenance work order was opened for the east gallery at 7:45 PM.",
         "source": "Maintenance office", "related": ["Michael Chen", "East Gallery"]},
        {"id": "E3", "title": "Witness statement A", "type": "Witness statement",
         "description": "A visitor said they saw Alex near the east gallery around 8:00 PM.",
         "source": "Visitor interview", "related": ["Alex Morgan", "East Gallery"]},
        {"id": "E4", "title": "Witness statement B", "type": "Witness statement",
         "description": "A staff member said Alex told them he left the museum at 7:30 PM.",
         "source": "Staff interview", "related": ["Alex Morgan", "Museum Exit"]},
        {"id": "E5", "title": "Camera status report", "type": "Technical log",
         "description": "The east gallery camera stopped recording at 7:52 PM and resumed at 8:11 PM.",
         "source": "Camera maintenance report", "related": ["East Gallery", "Camera System"]},
        {"id": "E6", "title": "Exhibition access list", "type": "Access record",
         "description": "Sarah approved the exhibition access list. Daniel appears as an invited visitor.",
         "source": "Curator office", "related": ["Sarah Reed", "Daniel Brooks", "Exhibition Hall"]},

        {"id": "E7", "title": "Display Case Access Audit", "type": "Technical log",
         "description": "The display case audit records an opening at 8:03 PM using maintenance override key M-04. The key was exclusively assigned to Michael Chen.",
         "source": "Exhibition security system", "related": ["Michael Chen", "East Gallery", "Display Case"]},

        {"id": "E8", "title": "Recovered Diamond Necklace", "type": "Physical evidence",
         "description": "During a follow-up investigation, the missing diamond necklace was recovered from a concealed compartment inside Michael Chen's assigned maintenance tool cabinet.",
         "source": "Museum investigation team", "related": ["Michael Chen", "Maintenance Storage Room", "Diamond Necklace"]},

    ]
   
    events = [
        {"time": "2026-12-25 19:00", "event": "Private exhibition begins", "source": "Event schedule"},
        {"time": "2026-12-25 19:35", "event": "Alex enters the security control room", "source": "Security desk log"},
        {"time": "2026-12-25 19:45", "event": "Maintenance work order opened", "source": "Maintenance work order"},
        {"time": "2026-12-25 19:52", "event": "East gallery camera stops recording", "source": "Camera status report"},
        {"time": "2026-12-25 20:00", "event": "Visitor reports seeing someone near the east gallery", "source": "Witness statement A"},
        {"time": "2026-12-25 20:03", "event": "Display case opened using maintenance override key M-04", "source": "Display Case Access Audit"},
        {"time": "2026-12-25 20:11", "event": "East gallery camera resumes recording", "source": "Camera status report"},
        {"time": "2026-12-25 20:20", "event": "Missing necklace reported", "source": "Museum incident log"},
        {"time": "2026-12-25 21:00", "event": "Missing necklace recovered from Michael Chen's assigned maintenance tool cabinet", "source": "Recovered Diamond Necklace"},
    ]

    return {
        "id": "CASE-001",
        "title": "The Missing Diamond",
        "status": "Open",
        "summary": "A diamond necklace disappeared during a private museum exhibition. Four people had relevant access or proximity. Review the records and build an evidence-based theory.",
        "suspects": suspects,
        "evidence": evidence,
        "events": events,
    }
