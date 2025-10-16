
Installed:

To run the example queries, you don't need to use/install python.
```
pip install aiohttp
pip install gql
pip install load_dotenv
pip install websockets
```
For django usage:
```
pip install django  
pip install psycopg
```

You'll also need to create the Database worlds & run the django migrations.


# Project Structure
The worlds_challenge directory is the top level django project
The challenge directory is the home of the "app"
The graphdata directory is where the Example Queries are (each file is runnable by itself).


# Django Project 
The UI / Visualization is done with Django
The Database is a Postgresql Database (see Docker & compose files)
    Admin is useful for debugging if you want to see/inspect the db.

This might be overkill for a simple project like this, 
but it's an easy way to incorporate a database & easily see the data
using DJango's tooling.

# Observations
 * As noted in the challenge documentation several fields didn't have data.
 * Additional And/Or filter-criteria don't work because they are only to have one time, and time is a required item (most of the time).
 * The Worlds GQL server uses UTC Time
 * Focused on the query aggregation (as historical data gives good insights) as that would inform what we would alert on.

# Notes:
 * Used UTC Timezone

# Out of Scope
 * Testing
 * Productionization
 * Making this all user friendly all in the UI (e.g. home/user/etc. pages)
 * Using threading to allow the query creation to happen in the background.

# TODO:
 * The docker only runs in development mode and would need to be productionized.
 * Passwords are not secure-- and more time would need to be spent making environment appropriate & secure.
