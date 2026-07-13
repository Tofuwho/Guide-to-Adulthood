import json
import datetime
from django.test import TestCase, Client
from django.urls import reverse
from navigator.models import GovService
from navigator.matcher import match_query

class GovServiceTestCase(TestCase):
    def setUp(self):
        # Set up a few GovService entries for testing
        self.passport = GovService.objects.create(
            agency="Department of Foreign Affairs",
            service_name="Passport Application",
            requirements=["PSA Birth Certificate", "Valid ID"],
            fees="₱950.00",
            processing_time="10 days",
            office_location="DFA Office",
            source_url="https://passport.gov.ph",
            last_verified=datetime.date(2026, 7, 14),
            synonyms=["passport", "travel document", "dfa", "paano kumuha ng passport"]
        )
        self.nbi = GovService.objects.create(
            agency="National Bureau of Investigation",
            service_name="NBI Clearance",
            requirements=["Two Valid IDs"],
            fees="₱155.00",
            processing_time="Same day",
            office_location="NBI Main Office",
            source_url="https://clearance.nbi.gov.ph",
            last_verified=datetime.date(2026, 7, 14),
            synonyms=["nbi", "clearance", "criminal record", "hit", "biometrics"]
        )

    def test_exact_service_name_match(self):
        match = match_query("Passport Application")
        self.assertIsNotNone(match)
        self.assertEqual(match.id, self.passport.id)

    def test_synonym_match(self):
        match = match_query("paano kumuha ng passport")
        self.assertIsNotNone(match)
        self.assertEqual(match.id, self.passport.id)
        
        match2 = match_query("nbi clearance hit")
        self.assertIsNotNone(match2)
        self.assertEqual(match2.id, self.nbi.id)

    def test_partial_match(self):
        match = match_query("nbi clear")
        self.assertIsNotNone(match)
        self.assertEqual(match.id, self.nbi.id)

    def test_no_match(self):
        match = match_query("how to cook adobo")
        self.assertIsNull = self.assertIsNone(match)

    def test_empty_query(self):
        self.assertIsNone(match_query(""))
        self.assertIsNone(match_query(None))


class GovNavigatorViewsTestCase(TestCase):
    def setUp(self):
        self.client = Client()
        self.passport = GovService.objects.create(
            agency="Department of Foreign Affairs",
            service_name="Passport Application",
            requirements=["PSA Birth Certificate", "Valid ID"],
            fees="₱950.00",
            processing_time="10 days",
            office_location="DFA Office",
            source_url="https://passport.gov.ph",
            last_verified=datetime.date(2026, 7, 14),
            synonyms=["passport", "travel document", "dfa"]
        )

    def test_chat_home_view(self):
        response = self.client.get(reverse('navigator:chat_home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'navigator/chat.html')

    def test_chat_message_endpoint_match(self):
        url = reverse('navigator:chat_message')
        response = self.client.post(
            url,
            data=json.dumps({"query": "passport"}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data['matched'])
        self.assertEqual(data['service']['service_name'], "Passport Application")
        self.assertEqual(data['service']['fees'], "₱950.00")

    def test_chat_message_endpoint_no_match(self):
        url = reverse('navigator:chat_message')
        response = self.client.post(
            url,
            data=json.dumps({"query": "unknown service"}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertFalse(data['matched'])
        self.assertIn("I don't have verified info on that yet", data['message'])

    def test_chat_message_invalid_payload(self):
        url = reverse('navigator:chat_message')
        # Empty string instead of JSON
        response = self.client.post(url, data="", content_type="application/json")
        self.assertEqual(response.status_code, 400)
        
        # Missing query parameter
        response = self.client.post(
            url,
            data=json.dumps({}),
            content_type="application/json"
        )
        self.assertEqual(response.status_code, 400)
