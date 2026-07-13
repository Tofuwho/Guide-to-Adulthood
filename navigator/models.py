from django.db import models

class GovService(models.Model):
    agency = models.CharField(max_length=200, help_text="e.g., NBI, DFA, PSA")
    service_name = models.CharField(max_length=200, help_text="e.g., NBI Clearance, Passport Application")
    requirements = models.JSONField(help_text="JSON list of requirements as strings")
    fees = models.TextField(help_text="Fees details, including any exemptions (e.g. First-time job seekers)")
    processing_time = models.CharField(max_length=200, help_text="Processing time details")
    office_location = models.TextField(help_text="Where this service is processed")
    source_url = models.URLField(help_text="Official source Citizen's Charter URL")
    last_verified = models.DateField(help_text="Date when this information was last verified")
    synonyms = models.JSONField(default=list, blank=True, help_text="JSON list of search keywords/synonyms")

    def __str__(self):
        return f"{self.agency} - {self.service_name}"
