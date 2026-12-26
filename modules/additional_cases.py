
def get_additional_cases():

    blackwood = {
        "id": "CASE-002",
        "title": "Murder at Blackwood Manor",
        "status": "Open",
        "summary": (
            "A wealthy businessman, Richard Blackwood, was found dead "
            "in his private study during an exclusive gathering at "
            "Blackwood Manor. Five guests had access to the mansion. "
            "Their statements, relationships and movements raise "
            "questions about what happened that evening."
        ),

        "suspects": [
            {
                "id": "S1",
                "name": "Victoria Blackwood",
                "role": "Business partner",
                "description": (
                    "Richard's business partner of twelve years. "
                    "Their relationship had recently become strained "
                    "over a disputed company merger."
                )
            },
            {
                "id": "S2",
                "name": "James Carter",
                "role": "Personal assistant",
                "description": (
                    "Richard's personal assistant who managed his "
                    "schedule and had access to his private study."
                )
            },
            {
                "id": "S3",
                "name": "Olivia Bennett",
                "role": "Family friend",
                "description": (
                    "A close family friend who attended the gathering. "
                    "She claims she spent most of the evening in the "
                    "library."
                )
            },
            {
                "id": "S4",
                "name": "Thomas Reed",
                "role": "Head of security",
                "description": (
                    "Responsible for mansion security. His patrol "
                    "records contain an unexplained gap."
                )
            },
            {
                "id": "S5",
                "name": "Daniel Blackwood",
                "role": "Nephew",
                "description": (
                    "Richard's nephew and a potential beneficiary of "
                    "a recently revised family inheritance document."
                )
            }
        ],

        "evidence": [
            {
                "id": "E1",
                "title": "Study Access Log",
                "type": "Digital Record",
                "source": "Mansion Security System",
                "description": (
                    "The electronic access log records James Carter "
                    "entering the private study at 8:15 PM."
                ),
                "related": ["James Carter", "Private Study"]
            },
            {
                "id": "E2",
                "title": "Torn Contract",
                "type": "Document",
                "source": "Private Study Desk",
                "description": (
                    "A torn business agreement between Richard and "
                    "Victoria was discovered inside the study. "
                    "The document refers to a disputed company merger."
                ),
                "related": ["Victoria Blackwood", "Private Study"]
            },
            {
                "id": "E3",
                "title": "Library Witness Statement",
                "type": "Witness statement",
                "source": "Guest Interview",
                "description": (
                    "Olivia Bennett stated that she remained in the "
                    "library from 8:00 PM until approximately 8:40 PM."
                ),
                "related": ["Olivia Bennett", "Library"]
            },
            {
                "id": "E4",
                "title": "Security Patrol Report",
                "type": "Security Record",
                "source": "Security Office",
                "description": (
                    "Thomas Reed's patrol report contains no recorded "
                    "entry between 8:10 PM and 8:35 PM."
                ),
                "related": ["Thomas Reed", "East Corridor"]
            },
            {
                "id": "E5",
                "title": "Revised Inheritance Document",
                "type": "Document",
                "source": "Family Records",
                "description": (
                    "A recently revised inheritance document lists "
                    "Daniel Blackwood as a major beneficiary."
                ),
                "related": ["Daniel Blackwood", "Family Office"]
            },
            {
                "id": "E6",
                "title": "Dining Room Photograph",
                "type": "Photographic Record",
                "source": "Guest Camera",
                "description": (
                    "A photograph taken at 8:20 PM shows Victoria "
                    "Blackwood in the dining room with two guests."
                ),
                "related": ["Victoria Blackwood", "Dining Room"]
            },
            {
                "id": "E7",
                "title": "Telephone Record",
                "type": "Digital Record",
                "source": "Telephone System",
                "description": (
                    "A call was placed from the study telephone "
                    "at 8:05 PM. The available record does not "
                    "identify the person who made the call."
                ),
                "related": ["Private Study"]
            },
            {
                "id": "E8",
                "title": "Medical Examination Report",
                "type": "Medical Record",
                "source": "Fictional Case Medical Examiner",
                "description": (
                    "The fictional examination report estimates "
                    "Richard's death occurred between 8:10 PM "
                    "and 8:40 PM. The estimate is not an exact time."
                ),
                "related": ["Richard Blackwood", "Private Study"]
            },
            {
                "id": "E9",
                "title": "Study Document Fingerprint Report",
                "type": "Forensic Record",
                "source": "Fictional Investigation Laboratory",
                "description": (
                    "A document recovered from the private study "
                    "contains James Carter's fingerprints on a recently "
                    "handled page connected to Richard's business affairs."
                ),
                "related": ["James Carter", "Private Study"]
            },
            {
                "id": "E10",
                "title": "Hidden Financial Agreement",
                "type": "Document",
                "source": "Locked Office Drawer",
                "description": (
                    "A hidden agreement reveals that James Carter "
                    "was promised a large payment if Richard Blackwood "
                    "could no longer interfere with a disputed "
                    "business arrangement."
                ),
                "related": [
                    "James Carter",
                    "Richard Blackwood",
                    "Private Study"
                ]
            }
        ],

        "events": [
            {
                "time": "1900",
                "event": "Guests arrive at Blackwood Manor.",
                "source": "Guest Register"
            },
            {
                "time": "1930",
                "event": "Richard meets Victoria in the dining room.",
                "source": "Guest Statement"
            },
            {
                "time": "2005",
                "event": "A telephone call is placed from the study.",
                "source": "Telephone Record"
            },
            {
                "time": "2015",
                "event": "James Carter enters the private study.",
                "source": "Study Access Log"
            },
            {
                "time": "2020",
                "event": "A photograph captures Victoria in the dining room.",
                "source": "Guest Camera"
            },
            {
                "time": "2035",
                "event": "Thomas Reed's security patrol record resumes.",
                "source": "Security Patrol Report"
            },
            {
                "time": "2045",
                "event": "A guest reports finding Richard unresponsive.",
                "source": "Guest Statement"
            },
            {
                "time": "2100",
                "event": "Emergency services are contacted.",
                "source": "Incident Report"
            },
            {
                "time": "2115",
                "event": "A document connected to James Carter is examined during the investigation.",
                "source": "Study Document Fingerprint Report"
            },
            {
                "time": "2130",
                "event": "A hidden financial agreement connected to James Carter is recovered.",
                "source": "Hidden Financial Agreement"
            }
        ]
    }

    cyber = {
        "id": "CASE-003",
        "title": "The Cyber Intrusion",
        "status": "Open",
        "summary": (
            "Confidential research files have been leaked from "
            "NovaTech Solutions. Five employees had access to the "
            "company's internal systems. Investigators must examine "
            "digital records, access logs and employee statements "
            "to identify how the breach occurred."
        ),

        "suspects": [
            {
                "id": "S1",
                "name": "Ethan Cole",
                "role": "Systems Administrator",
                "description": (
                    "Managed the company's servers and had "
                    "privileged access to internal systems."
                )
            },
            {
                "id": "S2",
                "name": "Mia Thompson",
                "role": "Research Scientist",
                "description": (
                    "Worked on the confidential research project "
                    "and had access to the leaked files."
                )
            },
            {
                "id": "S3",
                "name": "Ryan Foster",
                "role": "Cybersecurity Analyst",
                "description": (
                    "Monitored network activity and investigated "
                    "unusual security alerts."
                )
            },
            {
                "id": "S4",
                "name": "Sophia Grant",
                "role": "Project Manager",
                "description": (
                    "Coordinated the research team and managed "
                    "project permissions."
                )
            },
            {
                "id": "S5",
                "name": "Noah Bennett",
                "role": "External IT Consultant",
                "description": (
                    "Provided technical support and had temporary "
                    "remote access to company systems."
                )
            }
        ],

        "evidence": [
            {
                "id": "E1",
                "title": "Server Access Log",
                "type": "Digital Record",
                "source": "NovaTech Server",
                "description": (
                    "The server log records Ethan Cole's administrator "
                    "account accessing the research directory at 9:15 PM."
                ),
                "related": ["Ethan Cole", "Research Directory"]
            },
            {
                "id": "E2",
                "title": "Unusual Login Alert",
                "type": "Security Record",
                "source": "Network Monitoring System",
                "description": (
                    "A login to the company network was recorded "
                    "from an unfamiliar device at 9:20 PM."
                ),
                "related": ["Unknown Device", "Company Network"]
            },
            {
                "id": "E3",
                "title": "Research Team Statement",
                "type": "Witness statement",
                "source": "Internal Interview",
                "description": (
                    "Mia Thompson stated that she finished her work "
                    "and left the research department at 8:45 PM."
                ),
                "related": ["Mia Thompson", "Research Department"]
            },
            {
                "id": "E4",
                "title": "Firewall Report",
                "type": "Security Record",
                "source": "Company Firewall",
                "description": (
                    "The firewall recorded an unusual outbound data "
                    "transfer at 9:30 PM. The destination requires "
                    "further examination."
                ),
                "related": ["Company Network", "External Server"]
            },
            {
                "id": "E5",
                "title": "Permission Change Record",
                "type": "Digital Record",
                "source": "Access Management System",
                "description": (
                    "Project permissions were modified using an "
                    "account associated with Sophia Grant at 8:55 PM."
                ),
                "related": ["Sophia Grant", "Research Directory"]
            },
            {
                "id": "E6",
                "title": "Security Analyst Report",
                "type": "Document",
                "source": "Cybersecurity Department",
                "description": (
                    "Ryan Foster documented repeated failed login "
                    "attempts before the unusual network activity."
                ),
                "related": ["Ryan Foster", "Company Network"]
            },
            {
                "id": "E7",
                "title": "Remote Access Session",
                "type": "Digital Record",
                "source": "Remote Support System",
                "description": (
                    "A remote support session associated with "
                    "Noah Bennett's consultant account was active "
                    "at 9:25 PM."
                ),
                "related": ["Noah Bennett", "Remote Access System"]
            },
            {
                "id": "E8",
                "title": "Leaked File Metadata",
                "type": "Digital Document",
                "source": "Recovered Research File",
                "description": (
                    "The recovered file metadata indicates that "
                    "the document was modified at 9:28 PM. "
                    "The metadata does not identify the person "
                    "responsible for the modification."
                ),
                "related": ["Research Directory", "External Server"]
            },
            {
                "id": "E9",
                "title": "Remote Session Attribution Audit",
                "type": "Digital Forensic Record",
                "source": "Fictional Digital Investigation Unit",
                "description": (
                    "A detailed audit links the unauthorized access "
                    "to the remote session recorded at 9:25 PM. "
                    "The session's device certificate matches the "
                    "consultant laptop assigned exclusively to "
                    "Noah Bennett. The audit also links this session "
                    "to the research file activity recorded at 9:28 PM."
                ),
                "related": [
                    "Noah Bennett",
                    "Remote Access System",
                    "Research Directory"
                ]
            },
            {
                "id": "E10",
                "title": "External Account and Payment Record",
                "type": "Financial and Digital Record",
                "source": "Fictional Investigation Records",
                "description": (
                    "Investigators traced the destination of the "
                    "outbound transfer to an external account "
                    "registered to Noah Bennett's consulting business. "
                    "A recovered payment agreement between Noah and "
                    "an outside party promised him money in exchange "
                    "for confidential NovaTech research files."
                ),
                "related": [
                    "Noah Bennett",
                    "External Server",
                    "NovaTech Solutions"
                ]
            }
        ],

        "events": [
            {
                "time": "2030",
                "event": "Research team finishes its scheduled work.",
                "source": "Department Log"
            },
            {
                "time": "2045",
                "event": "Mia Thompson reports leaving the department.",
                "source": "Research Team Statement"
            },
            {
                "time": "2055",
                "event": "Project permissions are modified.",
                "source": "Permission Change Record"
            },
            {
                "time": "2115",
                "event": "Ethan Cole's administrator account accesses the research directory.",
                "source": "Server Access Log"
            },
            {
                "time": "2120",
                "event": "An unfamiliar device logs into the company network.",
                "source": "Unusual Login Alert"
            },
            {
                "time": "2125",
                "event": "A remote support session is active.",
                "source": "Remote Access Session"
            },
            {
                "time": "2128",
                "event": "The recovered research file is modified.",
                "source": "Leaked File Metadata"
            },
            {
                "time": "2130",
                "event": "An unusual outbound data transfer is recorded.",
                "source": "Firewall Report"
            },
            {
                "time": "2140",
                "event": "Investigators link the unauthorized file activity to Noah Bennett's assigned consultant device.",
                "source": "Remote Session Attribution Audit"
            },
            {
                "time": "2150",
                "event": "The external transfer destination and payment agreement are linked to Noah Bennett's consulting business.",
                "source": "External Account and Payment Record"
            }
        ]
    }

    return [blackwood, cyber]
