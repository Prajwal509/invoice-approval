# Week 1
## Task 1

/health does not check the database since the app does not fail if the database does not respond. Instead it can have a /ready check which shall inform if the DB is ready to serve the traffic from app or not. If database fails, failing /health will need app restart and won't fix the DB.

## Task 2

- Why is money NUMERIC and not float? --> Due to precision issues in storing float.  
- Why is the pair unique (vendor, invoice_number), and not invoice_number alone? --> Because same vendor can have different invoice_number, vice-versa.   
- Why does the database enforce this, and not only Python? --> On concurrent requests that are same, if only Python checks it, it won't find an entry for each one. So DB needs to enforce this as one entry will prevent the other.

## Task 3

- Why are InvoiceCreate and InvoiceRead separate classes? --> Because they are performing different functions in the whole system. Create is getting the data from the client and Read is the response sent back and they differ in what they return, since Create does not contain certain fields like id which will be created by the system and returned in Read.
- Why does the service raise DuplicateInvoiceError instead of returning 409 itself? --> 409 is a web word, and the service should also work where there is no web request, such as a background job, so the route does the translation to 409. 
- Why use Alembic migrations instead of create_all()? --> create_all() skips tables that already exist, so it can never add a column to them, while a migration changes the table and keeps its rows.
- Why do the tests use a separate database that starts empty each time? --> Since they shall not interfere with the production db.