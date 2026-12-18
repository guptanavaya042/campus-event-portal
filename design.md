# Design Process

The portal was designed in Figma first: wireframes → user flow → high-fidelity responsive screens.
> Add your Figma link or exported screenshots here (e.g. `docs/screens/home.png`).

## Users
- **Students** who want to find events and sign up quickly
- **Volunteers** who want to help organise events

## User Flow
```mermaid
flowchart LR
    A[Home: browse events] --> B[Search / filter]
    B --> C[Event details]
    A --> C
    C --> D[Registration form]
    D -->|valid| E[Confirmation summary]
    D -->|error| D
    A --> F[My registrations]
```

## Screens
| Screen | Purpose |
|--------|---------|
| Home | Event cards, search bar, category filter |
| Event details | Description, date, venue, seats left, register button |
| Registration | Short form with clear error messages |
| Confirmation | Summary with confirmation number |
| My registrations | Email lookup of past sign-ups |

## Design Decisions
- One primary action per screen (Register / Confirm)
- Indigo accent colour with plenty of white space for readability
- Card layout that collapses to one column on mobile
- Inline validation messages that explain how to fix the problem
