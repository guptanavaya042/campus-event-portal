# Campus Event & Club Portal

A small web application where students can discover campus club events, workshops and hackathons, and register either as an **attendee** or a **volunteer**. Built as a first-year project to practise UI/UX design together with a simple backend.

## Features
- Browse events with **search** and **category filter**
- Event detail page showing date, venue and **seats left**
- Registration form with **validation** (name, registration number, email, role)
- **Duplicate prevention**: one registration per email per event
- Automatic **confirmation summary** with a confirmation number
- **My Registrations** page to look up registrations by email
- Responsive layout that works on phones and laptops

## Tech Stack
| Layer | Tools |
|-------|-------|
| UI/UX design | Figma (wireframes, user flows, high-fidelity prototype) |
| Frontend | HTML5, CSS3 (Jinja2 templates) |
| Backend | Python 3, Flask |
| Database | SQLite |

## Project Structure
```
campus-event-portal/
├── app.py              # Flask routes and validation
├── database.py         # SQLite schema, connection helper, sample data
├── requirements.txt
├── templates/          # HTML pages (Jinja2)
├── static/style.css    # Styling
└── docs/design.md      # Design process: user flows and wireframes
```

## Getting Started
```bash
git clone https://github.com/guptanavaya042/campus-event-portal.git
cd campus-event-portal
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser. The database (`portal.db`) and six sample events are created automatically on first run.

## Database Design
- **events**(id, title, club, category, event_date, venue, description, capacity)
- **registrations**(id, event_id → events.id, name, reg_number, email, role, created_at) with a `UNIQUE(event_id, email)` constraint

## Design
The interface was designed in Figma before coding. See [docs/design.md](docs/design.md) for the user flow and screen list.

## What I Learned
- Turning a Figma design into responsive HTML/CSS
- Building routes and form validation with Flask
- Designing a relational schema and using parameterised SQL queries to avoid SQL injection

## Future Improvements
- Student login and an admin dashboard for clubs to add events
- Email delivery of confirmations
- Event posters and calendar export

## Author
**Navaya Gupta** — B.Tech CSE, SRM Institute of Science and Technology
