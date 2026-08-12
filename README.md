# Ahmad Estate
Ahmad Estate is a real estate listing platform I built to showcase properties from across Pakistan in a clean, functional way. This repository contains the backend code that powers the application — handling property data, search, and everything the frontend needs to display listings properly.

## About the Project
The idea behind Ahmad Estate was to build something that actually feels like a real product rather than just a demo. It currently includes 24 property listings spread across major Pakistani cities, and the whole thing is designed around a jaali motif theme to give it a distinct, local visual identity instead of looking like a generic template.
The backend is built with Python using FastAPI, and it uses SQLite as the database, which keeps things lightweight and easy to set up without needing to install or configure a separate database server. On the frontend side, the project uses plain HTML, CSS, and JavaScript, so it's fast to load and doesn't depend on any heavy frameworks.

## What It Can Do
At its core, the backend handles serving property listings, letting users search and filter through them, and returning property details when someone clicks into a specific listing. It's structured so that adding new properties, expanding the filtering logic, or connecting a more advanced database later wouldn't require rewriting everything from scratch.

## Tech Stack
The project is built primarily with Python and FastAPI on the backend, with SQLite handling data storage. The frontend is kept simple intentionally, using HTML, CSS, and vanilla JavaScript rather than a JS framework, since the focus was on speed and clarity rather than complexity.

## Running the Project Locally
To get this running on your own machine, start by cloning the repository:

```bash
git clone https://github.com/your-username/ahmad-estate.git
cd ahmad-estate
```
Then install the required Python packages:

```bash
pip install -r requirements.txt
```
Once that's done, you can start the backend server. It's important to run this command from the project's root folder, not from inside the backend folder, otherwise you'll run into import errors:

```bash
python -m backend.main
```
or alternatively:
```bash
uvicorn backend.main:app --reload
```
After that, the server should be running at `http://127.0.0.1:8000`, and you can open the frontend files in your browser to see the site in action.

## A Note on Setup
If you run into a `ModuleNotFoundError` mentioning the backend module, it almost always means the script was run from inside a subfolder instead of the project's root directory. Running it from the root, as shown above, fixes that.

## What's Next
There's still room to grow this project further — things like adding proper authentication for agents, letting users submit their own listings, integrating a map view for location-based search, and supporting image uploads for properties are all on the list for future updates.

## About Me
I'm Ahmad Ali, a full stack developer based in Faisalabad, Pakistan, working mainly with Python, FastAPI, and modern frontend tools to build web applications and AI-powered tools for clients.
You can find more of my work here:
- LinkedIn: [add your LinkedIn URL]
- Upwork: [add your Upwork profile URL]
