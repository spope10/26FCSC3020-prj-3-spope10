# SecureTrack - Incident management service
# Author: Soni Pope

from src.app import db
from src.models import Incident


def create_incident(form, user_id):
    incident = Incident(user_id=user_id)
    update_incident(incident, form)


def get_incidents(user_id):
    return Incident.query.filter_by(user_id=user_id).all()


def update_incident(incident, form):
    incident.title = form.title.data
    incident.description = form.description.data
    incident.severity = form.severity.data
    incident.status = form.status.data

    db.session.add(incident)
    db.session.commit()


def delete_incident(incident):
    db.session.delete(incident)
    db.session.commit()
