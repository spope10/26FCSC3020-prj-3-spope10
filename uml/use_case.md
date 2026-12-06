# SecureTrack Use Case Diagram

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
