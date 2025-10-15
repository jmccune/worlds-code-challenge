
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



# TODO:
 * THe docker only runs in development mode and would need to be productionized.
 * Passwords are not secure-- and more time would need to be spent making environment appropriate & secure.
