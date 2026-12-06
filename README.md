# Overview

## SecureTrack

Author: Soni Pope

Project Type: One-person project

SecureTrack is a web application designed to help users report,
organize, and manage cybersecurity incidents. Its mission is to
provide a simple and secure way to track incidents, monitor their
severity, and update their status.

Each user can manage their own incidents while keeping their
information private from other users.

Repository: https://github.com/spope10/26FCSC3020-prj-3-spope10

## Use Case Diagram

```mermaid
flowchart LR
    User((User))

    subgraph SecureTrack
        UC1([Register])
        UC2([Login / Logout])
        UC3([Report Incident])
        UC4([View Incidents])
        UC5([Edit Incident])
        UC6([Delete Incident])
    end

    User --- UC1
    User --- UC2
    User --- UC3
    User --- UC4
    User --- UC5
    User --- UC6
```

# Design

## User Stories

### US#1 - User Registration (3 points)

As a new user, I want to create an account so that I can use SecureTrack.

Given that I provide valid registration information, when I submit
the registration form, then my account is created.

### US#2 - User Authentication (3 points)

As a registered user, I want to log in and log out so that I can
securely access my account.

Given that I have valid credentials, when I log in, then I can
access my account. When I log out, my session ends.

### US#3 - Report Incident (3 points)

As a user, I want to report a cybersecurity incident so that
I can keep track of security issues.

Given that I am logged in, when I submit valid incident details,
then the incident is saved to my account.

### US#4 - View Incidents (2 points)

As a user, I want to view my incidents so that I can monitor
reported security issues.

Given that I am logged in, when I open My Incidents,
then only my own incidents are displayed.

### US#5 - Edit Incident (3 points)

As a user, I want to update an incident so that its information
and status remain accurate.

Given that I own an incident, when I edit and save its details,
then the updated information is displayed.

### US#6 - Delete Incident (2 points)

As a user, I want to delete an incident so that I can remove
records that are no longer needed.

Given that I own an incident, when I delete it,
then it is removed from my incident list.

## Sequence Diagram

US#3 - Report Incident

```mermaid
sequenceDiagram
    actor User
    participant Browser
    participant Route
    participant IncidentService
    participant Database

    User->>Browser: Enter incident details
    Browser->>Route: POST /incidents/create
    Route->>Route: Validate form
    Route->>IncidentService: create_incident()
    IncidentService->>Database: Save incident
    Database-->>IncidentService: Commit successful
    IncidentService-->>Route: Return
    Route-->>Browser: Redirect to incidents
    Browser-->>User: Display incident list
```

## Model

```mermaid
classDiagram
    class User {
        +Integer id
        +String name
        +String email
        +String password_hash
        +set_password(password)
        +check_password(password)
    }

    class Incident {
        +Integer id
        +String title
        +Text description
        +String severity
        +String status
        +DateTime created_at
        +Integer user_id
    }

    User "1" -- "0..*" Incident : owns
```

# Development Process

SecureTrack was developed as a one-person project using Scrum.
The project was divided into three sprints. The first focused
on authentication, the second on incident management, and
the third on testing, deployment, and documentation.

|Sprint#|Goals|Start|End|Done|Observations|
|---|---|---|---|---|---|
|1|US#1, US#2|12/02/26|12/02/26|US#1, US#2|Authentication implemented|
|2|US#3-US#6|12/02/26|12/02/26|US#3-US#6|Incident management implemented|
|3|Testing, deployment, documentation|12/02/26|12/05/26|Testing and documentation|Docker deployment pending|

Scrum meeting notes are available in the [scrum](scrum/) folder.

## Burndown Chart

![SecureTrack Burndown Chart](scrum/burndown.png)

# Testing

White-box tests verified incident creation, retrieval,
updating, and deletion.

The Selenium black-box test verified the incident management
workflow through a web browser.

Security tests verified authentication requirements and
protection against unauthorized incident access.

|Test Type|Passed|Total|
|---|---:|---:|
|White-box|4|4|
|Black-box|1|1|
|Security|4|4|
|Total|9|9|

All nine automated tests passed in 13.085 seconds.

## Code Coverage

|Module|Coverage|
|---|---:|
|app.py|93%|
|forms.py|100%|
|models.py|100%|
|routes.py|85%|
|incident_service.py|100%|
|Total|92%|

Flake8 reported no errors.

[HTML Coverage Report](htmlcov/index.html)

# Deployment

A Dockerfile and frozen requirements.txt are included.
The application uses SQLite for database storage.

Docker deployment has not been verified because Docker
is unavailable on the development computer.

# Self and Team Evaluation

Your Name: Pope_Soni

Rating Scale: 1 (strongly disagree) to 5 (strongly agree).

- [5] I made meaningful contributions to the project.
- [5] My contributions were valuable to the project's success.
- [N/A] I supported collaboration within the team.
- [5] I took initiative and responsibility for my work.
- [5] I communicated effectively and was dependable.
- [N/A] I was present and available to the team as expected.
- [N/A] I fostered trust within the team.
- [N/A] I helped resolve team disagreements.
- [5] I took responsibility for project decisions.

I independently planned, designed, developed, tested, and
documented SecureTrack. I followed Scrum across three sprints
and resolved several technical issues during development.
I completed all six user stories and achieved 92% code coverage.
This project helped me improve my understanding of software
engineering, secure coding, automated testing, and Git workflows.

This is a one-person project. Teammate evaluations
are not applicable.



