# Week 1
## Task 1

/health does not check the database since the app does not fail if the database does not respond. Instead it can have a /ready check which shall inform if the DB is ready to serve the traffic from app or not. If database fails, failing /health will need app restart and won't fix the DB.

## Task 2

- Why is money NUMERIC and not float? --> Due to precision issues in storing float.  
- Why is the pair unique (vendor, invoice_number), and not invoice_number alone? --> Because two different vendors can use the same invoice_number, so the second vendor's valid bill would be wrongly refused.   
- Why does the database enforce this, and not only Python? --> On concurrent requests that are same, if only Python checks it, it won't find an entry for each one. So DB needs to enforce this as one entry will prevent the other.

## Task 3

- Why are InvoiceCreate and InvoiceRead separate classes? --> Because they are performing different functions in the whole system. Create is getting the data from the client and Read is the response sent back and they differ in what they return, since Create does not contain certain fields like id which will be created by the system and returned in Read.
- Why does the service raise DuplicateInvoiceError instead of returning 409 itself? --> 409 is a web word, and the service should also work where there is no web request, such as a background job, so the route does the translation to 409. 
- Why use Alembic migrations instead of create_all()? --> create_all() skips tables that already exist, so it can never add a column to them, while a migration changes the table and keeps its rows.
- Why do the tests use a separate database that starts empty each time? --> Since they shall not interfere with the production db, and bills left over from an earlier run would make the next run fail with 409.

## Task 4

- Why return the list in pages, with a maximum limit of 100? --> The app takes long or crashes since it has to fetch all the responses till the limit from the DB.
- Why sort by created_at and then by id? --> To get the latest data first, also id acts as a unique sorter.
- Why does a missing bill return 404, but an empty list return 200? --> /invoices/999 asks for one specific bill that does not exist, while an empty list is a valid answer meaning no invoice exists for the page asked.
- Why do invoice_id and offset have a maximum value? --> Python int has no size limit but Postgres integers do, so a bigger number would crash the query and return 500 instead of 422.

## Task 5

- Why is the date rule in the schema, but the duplicate rule in the database? --> The schema is a gatekeeper that sees only the request, which is enough to compare two dates, but a duplicate depends on the bills already saved, and only the database can check that safely when two requests arrive together.

## Task 6

- Why save a password hash instead of the password? --> A hash can't be turned back into the password, and because ours is slow and salted, a thief who steals the database can't guess passwords quickly.
- Why do a wrong password and an unknown email get the same reply? --> Different messages or reply times would let a stranger find out which emails have an account.
- Why does a token expire? --> Anyone holding a token can use it, so a stolen one should stop working after an hour.
- Why does the app fill in uploaded_by from the token? --> If the user sent it, they could upload bills in someone else's name.
- Why does another user's bill return 404 and not 403? --> 403 would confirm that the bill exists, which is already information the user should not have.
- Why does create_invoice check the name of the broken rule? --> Only the vendor and invoice_number rule means a duplicate; before this, a missing owner was also reported as "already exists".
- Why accept that a 409 reveals another user's bill exists? --> Paying the same bill twice is worse than a colleague learning that it is already in the system.
