import datetime
from django.core.management.base import BaseCommand
from navigator.models import GovService

class Command(BaseCommand):
    help = 'Seeds the database with 10 high-demand Philippine government services.'

    def handle(self, *args, **kwargs):
        services_data = [
            {
                "agency": "National Bureau of Investigation (NBI)",
                "service_name": "NBI Clearance",
                "requirements": [
                    "Two (2) valid government-issued IDs (original, readable, not expired)",
                    "Printed online appointment confirmation receipt",
                    "For first-time jobseekers: Barangay Certificate of First-Time Jobseeker (RA 11261)"
                ],
                "fees": "₱155.00 standard fee (₱130.00 clearance fee + ₱25.00 system/portal fee). FREE for first-time jobseekers under the First-Time Jobseekers Assistance Act (RA 11261) with a valid Barangay Certificate.",
                "processing_time": "Same day (if no 'hit', typically 30–90 minutes). 3 to 10 working days if there is a 'hit' (name match requiring manual verification).",
                "office_location": "NBI Clearance Outlets, select shopping malls (Robinsons, SM), or NBI Consular Offices. Personal appearance required for biometrics capture.",
                "source_url": "https://clearance.nbi.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["nbi", "clearance", "nbi clearance", "criminal record", "hit", "biometrics", "paano kumuha ng nbi", "nbi requirements", "nbi online", "nbi application"]
            },
            {
                "agency": "Department of Foreign Affairs (DFA)",
                "service_name": "Philippine Passport Application (New/Renewal)",
                "requirements": [
                    "Confirmed online appointment receipt (from passport.gov.ph)",
                    "Accomplished application form",
                    "PSA Birth Certificate (original and photocopy)",
                    "At least one (1) valid government-issued ID accepted by DFA (original and photocopy)",
                    "For married women using spouse's surname: PSA Marriage Certificate (original and photocopy)",
                    "For renewals: Present the most recent expiring/expired passport"
                ],
                "fees": "₱950.00 for Regular Processing. ₱1,200.00 for Expedited Processing. Penalty for lost/mutilated passport: ₱350.00.",
                "processing_time": "Regular: 10–12 business days. Expedited: 6 business days (Metro Manila) or 7 business days (outside Metro Manila).",
                "office_location": "DFA Consular Offices, Temporary Off-Site Passport Services (TOPS). Personal appearance is mandatory for photo and biometrics capture.",
                "source_url": "https://passport.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["passport", "travel document", "dfa", "passaporte", "renewal", "new passport", "paano kumuha ng passport", "passport requirements", "passport appointment", "red ribbon"]
            },
            {
                "agency": "Barangay Government (LGU)",
                "service_name": "Barangay Clearance",
                "requirements": [
                    "Valid government-issued ID",
                    "Proof of Residency (e.g. utility bill, lease contract, or certification from house owner)",
                    "Community Tax Certificate (Cedula)",
                    "Accomplished Application Form"
                ],
                "fees": "₱20.00 to ₱100.00 depending on the barangay's local ordinance. FREE for first-time jobseekers under RA 11261.",
                "processing_time": "Same day (usually within 10 to 30 minutes of application).",
                "office_location": "Local Barangay Hall serving your place of residence.",
                "source_url": "https://www.dilg.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["barangay clearance", "cedula", "residency clearance", "lgu clearance", "local clearance", "brgy clearance", "paano kumuha ng barangay clearance", "barangay clearance requirements"]
            },
            {
                "agency": "Barangay Government (LGU)",
                "service_name": "Barangay Certificate of Residency",
                "requirements": [
                    "Valid government-issued ID",
                    "Proof of Residency (utility bill showing address, or letter from landlord)",
                    "Community Tax Certificate (Cedula)"
                ],
                "fees": "₱20.00 to ₱50.00 depending on the barangay's local ordinance. FREE for first-time jobseekers under RA 11261.",
                "processing_time": "Same day (usually within 10 to 30 minutes).",
                "office_location": "Local Barangay Hall serving your place of residence.",
                "source_url": "https://www.dilg.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["barangay certificate", "residency certificate", "proof of residency", "certificate of residency", "brgy cert", "residency cert", "barangay certificate requirements"]
            },
            {
                "agency": "Philippine Statistics Authority (PSA)",
                "service_name": "PSA Birth Certificate Copy",
                "requirements": [
                    "Accomplished Application Form",
                    "Valid government-issued ID",
                    "For representatives: Authorization Letter signed by the owner and the representative's valid ID"
                ],
                "fees": "₱155.00 per copy if requested in-person at a PSA CRS outlet. ₱365.00 per copy if ordered online for door-to-door delivery.",
                "processing_time": "Same day for walk-in appointments at CRS outlets. 2–5 working days for online delivery in Metro Manila, and 3–8 working days for provinces.",
                "office_location": "PSA Civil Registration Services (CRS) Outlets, or online via PSAHelpline.ph or PSA Serbilis.",
                "source_url": "https://appointment.psa.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["birth certificate", "psa", "birth cert", "birth record", "secpa", "live birth", "certificate of live birth", "paano kumuha ng birth certificate", "psa birth certificate requirements", "psa online", "psa helpline", "psa serbilis"]
            },
            {
                "agency": "Social Security System (SSS)",
                "service_name": "Social Security (SS) Number Registration",
                "requirements": [
                    "Primary valid ID (UMID Card, PhilSys ID, Passport, Driver's License, or PRC Card) OR two secondary documents (e.g. PSA Birth Certificate, Baptismal Certificate, etc.)",
                    "Active personal email address",
                    "Active mobile phone number"
                ],
                "fees": "FREE (No registration or application fees). Membership contributions start once employed or voluntary contribution is paid.",
                "processing_time": "Instant to 1 working day (for online application via the SSS website). Same day if processed in-branch.",
                "office_location": "Online via the SSS Portal (www.sss.gov.ph) or at the nearest SSS Branch Office.",
                "source_url": "https://www.sss.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["sss", "social security", "sss number", "sss registration", "sss membership", "sss id", "umid", "paano kumuha ng sss", "sss requirements"]
            },
            {
                "agency": "Philippine Health Insurance Corporation (PhilHealth)",
                "service_name": "PhilHealth Member Registration",
                "requirements": [
                    "Two (2) accomplished copies of the PhilHealth Member Registration Form (PMRF)",
                    "Two (2) valid government-issued IDs (original and photocopy)",
                    "PSA Birth Certificate or Marriage Certificate (for verifying personal status details)",
                    "For self-employed/voluntary: Proof of income (optional/standard declaration)"
                ],
                "fees": "FREE (No registration fee for member number and basic paper ID card).",
                "processing_time": "Same day (usually within 1 hour) for in-person walk-ins at local offices. 3 to 5 working days for online registration processing.",
                "office_location": "PhilHealth Local Health Insurance Offices (LHIO), PhilHealth Express outlets, or online via the PhilHealth Member Portal.",
                "source_url": "https://www.philhealth.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["philhealth", "health insurance", "philhealth id", "philhealth number", "philhealth registration", "pmrf", "member data record", "mdr", "paano kumuha ng philhealth", "philhealth requirements"]
            },
            {
                "agency": "Home Development Mutual Fund (Pag-IBIG Fund)",
                "service_name": "Pag-IBIG Member Registration",
                "requirements": [
                    "Online: No physical documents required (completed registration form inputs only)",
                    "In-branch: Accomplished Member's Data Form (MDF) and one (1) valid government-issued ID"
                ],
                "fees": "FREE (No fee to register or get assigned your Membership ID (MID) number).",
                "processing_time": "Instant online (gives Registration Tracking Number or RTN). 2 working days for permanent MID assignment.",
                "office_location": "Online via the Virtual Pag-IBIG Portal or at any Pag-IBIG Branch Office.",
                "source_url": "https://www.pagibigfundservices.com",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["pag-ibig", "pagibig", "hdmf", "housing fund", "pagibig id", "pagibig number", "rtn", "mid", "pagibig registration", "paano kumuha ng pagibig", "pagibig requirements"]
            },
            {
                "agency": "Bureau of Internal Revenue (BIR)",
                "service_name": "TIN Registration (Taxpayer Identification Number)",
                "requirements": [
                    "Primary valid ID (e.g. Passport, PhilSys ID, UMID, Driver's License, or PSA Birth Certificate)",
                    "Active personal email address",
                    "For employees: Employer's details and BIR Form 1902",
                    "For self-employed: BIR Form 1901 and business registration/permits"
                ],
                "fees": "FREE (No registration fee for TIN issuance or initial digital/paper TIN card).",
                "processing_time": "Same day / Instant online via the BIR ORUS system. 1 working day if filed in-person at the local RDO.",
                "office_location": "Online via BIR Online Registration and Update System (ORUS) or at the local Revenue District Office (RDO) of your residence/business.",
                "source_url": "https://orus.bir.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["tin", "bir", "tax identification number", "tin number", "orus", "tin id", "tax registration", "paano kumuha ng tin", "tin requirements"]
            },
            {
                "agency": "Philippine Statistics Authority (PSA)",
                "service_name": "National ID Registration (PhilSys)",
                "requirements": [
                    "PSA Birth Certificate OR valid Passport, Driver's License, UMID, or any acceptable government-issued ID",
                    "Accomplished PhilSys Registration Form"
                ],
                "fees": "FREE (Initial registration and physical PhilID or digital ePhilID are free for all citizens).",
                "processing_time": "Biometrics capture takes 10–20 minutes at registration centers. Card delivery varies (several weeks to months, digital ePhilID is generated faster).",
                "office_location": "PhilSys Registration Centers, LGU registration sites, or select PSA outlets.",
                "source_url": "https://register.philsys.gov.ph",
                "last_verified": datetime.date(2026, 7, 14),
                "synonyms": ["national id", "philsys", "philid", "ephilid", "national id registration", "psa national id", "paano kumuha ng national id", "national id requirements"]
            }
        ]

        self.stdout.write("Seeding government services...")
        count = 0
        for data in services_data:
            obj, created = GovService.objects.update_or_create(
                agency=data["agency"],
                service_name=data["service_name"],
                defaults={
                    "requirements": data["requirements"],
                    "fees": data["fees"],
                    "processing_time": data["processing_time"],
                    "office_location": data["office_location"],
                    "source_url": data["source_url"],
                    "last_verified": data["last_verified"],
                    "synonyms": data["synonyms"]
                }
            )
            if created:
                count += 1
                self.stdout.write(self.style.SUCCESS(f"Created: {obj.service_name}"))
            else:
                self.stdout.write(self.style.WARNING(f"Updated: {obj.service_name}"))

        self.stdout.write(self.style.SUCCESS(f"Successfully seeded {count} new services."))
