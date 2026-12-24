# Week 1
## Task 1

/health does not check the database since the app does not fail if the database does not respond. Instead it can have a /ready check which shall inform if the DB is ready to serve the traffic from app or not. If database fails, failing /health will need app restart and won't fix the DB.