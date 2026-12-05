# SecureTrack - Incident security testing
# Author: Soni Pope

import unittest

from src.app import create_app, db
from src.models import User, Incident


class IncidentSecurityTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SECRET_KEY": "testing-only",
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "WTF_CSRF_ENABLED": False
        })

        self.context = self.app.app_context()
        self.context.push()
        self.client = self.app.test_client()

        owner = User(name="Owner", email="owner@example.com")
        owner.set_password("Password123")

        other = User(name="Other", email="other@example.com")
        other.set_password("Password123")

        db.session.add_all([owner, other])
        db.session.commit()

        incident = Incident(
            title="Private Incident",
            description="Confidential information",
            severity="High",
            status="Open",
            user_id=owner.id
        )

        db.session.add(incident)
        db.session.commit()
        self.incident_id = incident.id

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        db.engine.dispose()
        self.context.pop()

    def login_other_user(self):
        self.client.post("/login", data={
            "email": "other@example.com",
            "password": "Password123"
        })

    def test_unauthenticated_access(self):
        response = self.client.get("/incidents")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/login", response.location)

    def test_private_incident_visibility(self):
        self.login_other_user()
        response = self.client.get("/incidents")
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"Private Incident", response.data)

    def test_unauthorized_edit(self):
        self.login_other_user()
        response = self.client.get(
            f"/incidents/{self.incident_id}/edit"
        )
        self.assertEqual(response.status_code, 404)

    def test_unauthorized_delete(self):
        self.login_other_user()
        response = self.client.post(
            f"/incidents/{self.incident_id}/delete"
        )
        self.assertEqual(response.status_code, 404)
        self.assertIsNotNone(
            db.session.get(Incident, self.incident_id)
        )


if __name__ == "__main__":
    unittest.main()
