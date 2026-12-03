# SecureTrack - White-box testing
# Author: Soni Pope

import unittest
from types import SimpleNamespace

from src.app import create_app, db
from src.models import User
from src.services.incident_service import (
    create_incident, get_incidents,
    update_incident, delete_incident
)


class IncidentServiceTestCase(unittest.TestCase):

    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            "WTF_CSRF_ENABLED": False
        })

        self.context = self.app.app_context()
        self.context.push()

        self.user = User(
            name="Test User",
            email="test@example.com"
        )
        self.user.set_password("TestPassword123")
        db.session.add(self.user)
        db.session.commit()

        self.form = SimpleNamespace(
            title=SimpleNamespace(data="Suspicious Login"),
            description=SimpleNamespace(data="Failed login attempts"),
            severity=SimpleNamespace(data="High"),
            status=SimpleNamespace(data="Open")
        )

    def tearDown(self):
        db.session.remove()
        db.drop_all()
        db.engine.dispose()
        self.context.pop()

    def test_create_incident(self):
        create_incident(self.form, self.user.id)
        incidents = get_incidents(self.user.id)

        self.assertEqual(len(incidents), 1)
        self.assertEqual(incidents[0].title, "Suspicious Login")

    def test_get_incidents(self):
        create_incident(self.form, self.user.id)

        self.assertEqual(len(get_incidents(self.user.id)), 1)
        self.assertEqual(len(get_incidents(999)), 0)

    def test_update_incident(self):
        create_incident(self.form, self.user.id)
        incident = get_incidents(self.user.id)[0]

        self.form.status.data = "Resolved"
        update_incident(incident, self.form)

        self.assertEqual(incident.status, "Resolved")

    def test_delete_incident(self):
        create_incident(self.form, self.user.id)
        incident = get_incidents(self.user.id)[0]

        delete_incident(incident)

        self.assertEqual(len(get_incidents(self.user.id)), 0)


if __name__ == "__main__":
    unittest.main()
