# Week 1
## Task 1

/health does not check the database since the app does not fail if the database does not respond. Instead it can have a /ready check which shall inform if the DB is ready to serve the traffic from app or not. If database fails, failing /health will need app restart and won't fix the DB.

## Task 2

- Why is money NUMERIC and not float? --> Due to precision issues in storing float.  
- Why is the pair unique (vendor, invoice_number), and not invoice_number alone? --> Because same vendor can have different invoice_number, vice-versa.   
- Why does the database enforce this, and not only Python? --> On concurrent requests that are same, if only Python checks it, it won't find an entry for each one. So DB needs to enforce this as one entry will prevent the other.