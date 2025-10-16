# OVERVIEW

This is a code-challenge demo project to demonstrate how to use GraphQL to query the
development worlds server as described [here](https://developer.microsoft.worlds.io/) 
and otherwise meet the given requirements and set the path towards meeting the goals.

NOTE: To use the API you'll need the secrets set in the .env file.  :) 

Please Note this project was developed in 2 phases, and to run the EXAMPLE queries
you DO NOT NEED Django.   To use the database, see the visualizations  you'll need to use DJANGO.

This project should be considered like a proof of concept/prototype/showcase.
It was developed in a couple of days, and is still rough.

_Also, the Worlds Server-- isn't as fully capable as it seems upon first read of the documentation,
so some of what we do here ("filtering") ideally would be done on the server side.  As that's out
of scope (you often don't own the server) we demonstrate working around it._


# Project Structure
The worlds_challenge directory is the top level django project
The challenge directory is the home of the "app"
The graphdata directory is where the Example Queries are (each file is runnable by itself).


**Django Project**
The UI / Visualization is done with Django
The Database is a Postgresql Database (see Docker & compose files)
    Admin is useful for debugging if you want to see/inspect the db.

_This might be overkill for a simple project like this, 
but it's an easy way to incorporate a database & easily see the data
using DJango's tooling and allowed for the pulling of data from the database
(implied in the requirements)._


## Out of Scope
Because this is a coding exercise (with only a few days to implement something) there is a lot out of scope:
 * Testing
 * Significant Error Handling (see above-- that's what testing's for right?)
 * Productionization
   * Passwords & security
   * Deployment of docker container
   * Using a real server (and not the Django debug/local server) -- e.g setup to use ASGI
   * Etc. 
 * Making this all user friendly all in the UI (e.g. home/user/etc. pages)
   * There are still a lot of rough edges.  This makes it usable 
 * Using threading to allow the query creation to happen in the background.

# Features
 * Example Queries
   * query for subscription
   * mutation example to publish event
   * subscription to pull data
   * aggregation of data (v1)
   
 * UI that allows for:
   * Creation of an aggregation "query" (and then execution)
     * Specifying time framae
     * optional filtering terms dataSource and/or tags
   * Listing all completed aggregations 
   * Viewing the results of an aggregation (captured track information, tags found in the query 

 * Database Stores
   *  Datasources -- this ended up not being used in the UI, but could be...
   *  Aggregation Query & Result
     *  Track (linked to a particualr aggregation)

# Potential Features
 * The Subscription example could be extended into other classes that work like the aggregator.
     * wired to "capture" and write to the database.
     * wired to "publish" alerts...
 * Many other possible ways to extend the UI, filtering (back & front side), etc.)

# Development Notes:
 * AI & Search was used for lots of things.  (I'm very rusty with Django - and there are always config issues when making containers talk to each other. )
 * Phase I (Took 1st Day) was to complete the "example queries" of requirements 1 - 3.   
   * The mutation & queries weren't so bad.
   * Getting the connection & websockets connected took some time & lots of help from search.
 * Phase II (Took 2nd & 3fd Day) was to setup Docker & Do Visualization

# Observations
 * As noted in the challenge documentation several query results don't have data
   * Geofences was always empty
   * Getting the node/track data individually doesn't seem to work either.  
 * Additional And/Or filter-criteria don't work because they are only to have one time, and time is a required item (most of the time).
 * Both the App & The Worlds server use UTC time. 

# SETUP  

To run the example queries, you don't need to use/install Django, but the following are needed. 
```
# Phase I 
pip install aiohttp
pip install gql
pip install load_dotenv
pip install websockets
```

For django usage (for db & visualization)
```
# Phase II 
pip install django  
pip install psycopg
```

### Secrets
You'll need to set the secret information stored in the environment variables file: .env 
.env-sample is checked in and would be copied & populated to .env

Once that's done you can:

``` docker compose up ```

This should get you most of the way there-- but I think will fail on the first run
because the database may not be set up.

However, the database will need to be setup will need to be run before the python server will start up well. 
```
    python manage.py makemigrations challenge
    python manage.py migrate    
```
