# SecureTrack Class Diagram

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
