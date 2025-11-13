# Report web application

## User flow
1. User go to  web browser
   * Input = textarea = fill in question to retrieve data from database
   * Button = generate report
2. Web application with python and flask
   * 2.1 Recevice data from user filled in
   * 2.2 Create promt template from section Prompt template
   * 2.3 Call OpenAI API with openai package
   * 2.4 Receive SQL statement and query data from sqllite database from file `test_db.db`
   * 2.5 Generate response to user in html format in web


## Prompt template
```
Here is the schema for a database:
create table employees (
  id bigint primary key generated always as identity,
  name text,
  department text,
  salary numeric(10, 2),
  age int
);

Given this schema, can you output a SQL query to answer the following question? 
Only output the SQL query and nothing else.

Question: {data from user filled in}
```