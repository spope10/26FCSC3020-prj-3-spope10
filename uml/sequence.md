# SecureTrack Sequence Diagram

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
