---
title: "csvsql(1)"
name: "csvsql"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvsql/"
description: "csvsql – csvsql Documentation"
---

<p>csvsql – csvsql Documentation</p> <h2>DESCRIPTION</h2>
<p>Generate SQL statements for a CSV file or execute those statements directly on a database. In the latter case supports both creating tables and inserting data:</p> 
<pre>usage: csvsql [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
              [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-L LOCALE]
              [-S] [--blanks] [--null-value NULL_VALUES [NULL_VALUES ...]]
              [--date-format DATE_FORMAT] [--datetime-format DATETIME_FORMAT]
              [-H] [-K SKIP_LINES] [-v] [-l] [--zero] [-V]
              [-i {firebird,mssql,mysql,oracle,postgresql,sqlite,sybase}]
              [--db CONNECTION_STRING] [--query QUERIES] [--insert]
              [--prefix PREFIX] [--before-insert BEFORE_INSERT]
              [--after-insert AFTER_INSERT] [--tables TABLE_NAMES]
              [--no-constraints] [--unique-constraint UNIQUE_CONSTRAINT]
              [--no-create] [--create-if-not-exists] [--overwrite]
              [--db-schema DB_SCHEMA] [-y SNIFF_LIMIT] [-I]
              [--chunk-size CHUNK_SIZE]
              [FILE [FILE ...]]
Generate SQL statements for one or more CSV files, or execute those statements
directly on a database, and execute one or more SQL queries.
positional arguments:
  FILE                  The CSV file(s) to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  -i {mssql,mysql,oracle,postgresql,sqlite,duckdb,crate,ingres}, --dialect {mssql,mysql,oracle,postgresql,sqlite,duckdb,crate,ingres}
                        Dialect of SQL to generate. Cannot be used with --db.
  --db CONNECTION_STRING
                        If present, a SQLAlchemy connection string to use to
                        directly execute generated SQL on a database.
  --engine-option ENGINE_OPTION ENGINE_OPTION
                        A keyword argument to SQLAlchemy's create_engine(), as
                        a space-separated pair. This option can be specified
                        multiple times. For example: thick_mode True
  --query QUERIES       Execute one or more SQL queries delimited by --sql-
                        delimiter, and output the result of the last query as
                        CSV. QUERY may be a filename. --query may be specified
                        multiple times.
  --insert              Insert the data into the table. Requires --db.
  --prefix PREFIX       Add an expression following the INSERT keyword, like
                        OR IGNORE or OR REPLACE.
  --before-insert BEFORE_INSERT
                        Before the INSERT command, execute one or more SQL
                        queries delimited by --sql-delimiter. Requires
                        --insert.
  --after-insert AFTER_INSERT
                        After the INSERT command, execute one or more SQL
                        queries delimited by --sql-delimiter. Requires
                        --insert.
  --sql-delimiter SQL_DELIMITER
                        Delimiter separating SQL queries in --query, --before-
                        insert, and --after-insert.
  --tables TABLE_NAMES  A comma-separated list of names of tables to be
                        created. By default, the tables will be named after
                        the filenames without extensions or &quot;stdin&quot;.
  --no-constraints      Generate a schema without length limits or null
                        checks. Useful when sampling big tables.
  --unique-constraint UNIQUE_CONSTRAINT
                        A column-separated list of names of columns to include
                        in a UNIQUE constraint.
  --no-create           Skip creating the table. Requires --insert.
  --create-if-not-exists
                        Create the table if it does not exist, otherwise keep
                        going. Requires --insert.
  --overwrite           Drop the table if it already exists. Requires
                        --insert. Cannot be used with --no-create.
  --db-schema DB_SCHEMA
                        Optional name of database schema to create table(s)
                        in.
  -y SNIFF_LIMIT, --snifflimit SNIFF_LIMIT
                        Limit CSV dialect sniffing to the specified number of
                        bytes. Specify &quot;0&quot; to disable sniffing entirely, or
                        &quot;-1&quot; to sniff the entire file.
  -I, --no-inference    Disable type inference (and --locale, --date-format,
                        --datetime-format, --no-leading-zeroes) when parsing
                        the input.
  --chunk-size CHUNK_SIZE
                        Chunk size for batch insert into the table. Requires
                        --insert.
  --min-col-len MIN_COL_LEN
                        The minimum length of text columns.
  --col-len-multiplier COL_LEN_MULTIPLIER
                        Multiply the maximum column length by this multiplier
                        to accommodate larger values in later runs.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p>
<p>For information on connection strings and supported dialects refer to the <i>SQLAlchemy documentation</i>.</p>
<p>If you prefer not to enter your password in the connection string, store the password securely in a <i>PostgreSQL Password File</i>, a <i>MySQL Options File</i> or similar files for other systems.</p>
<p><b>NOTE:</b></p> <p>Using the <b>--query</b> option may cause rounding (in Python 2) or introduce <i>Python floating point issues</i> (in Python 3).</p><p><b>NOTE:</b></p> <p>If the CSV file was created from a JSON file using <i>in2csv</i>, remember to quote SQL columns properly. For example:</p> 
<pre>echo '{&quot;a&quot;:{&quot;b&quot;:&quot;c&quot;},&quot;d&quot;:&quot;e&quot;}' | in2csv -f ndjson | csvsql --query 'SELECT &quot;a/b&quot; FROM stdin'
</pre>
<p><b>NOTE:</b></p> <p>Alternatives to <i>csvsql</i> are <i>q</i> and <i>textql</i>.</p><h2>EXAMPLES</h2> <h3>Generate SQL statements</h3>
<p>Generate a statement in the PostgreSQL dialect:</p> 
<pre>csvsql -i postgresql examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<h3>Interact with a SQL database</h3>
<p>Create a table and import data from the CSV directly into PostgreSQL:</p> 
<pre>createdb test
csvsql --db postgresql:///test --tables fy09 --insert examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>For large tables it may not be practical to process the entire table. One solution to this is to analyze a sample of the table. In this case it can be useful to turn off length limits and null checks with the <b>--no-constraints</b> option:</p> 
<pre>head -n 20 examples/realdata/FY09_EDU_Recipients_by_State.csv | csvsql --no-constraints --tables fy09
</pre>
<p>Create tables for an entire directory of CSVs and import data from those files directly into PostgreSQL:</p> 
<pre>createdb test
csvsql --db postgresql:///test --insert examples/*_converted.csv
</pre>
<p>If those CSVs have identical headers, you can import them into the same table by using <i>csvstack</i> first:</p> 
<pre>createdb test
csvstack examples/dummy?.csv | csvsql --db postgresql:///test --insert
</pre>
<h3>Query and output CSV files using SQL</h3>
<p>You can use csvsql to &quot;directly&quot; query one or more CSV files. Please note that this will create an in-memory SQLite database, so it won't be very fast:</p> 
<pre>csvsql --query  &quot;SELECT m.usda_id, avg(i.sepal_length) AS mean_sepal_length FROM iris AS i JOIN irismeta AS m ON (i.species = m.species) GROUP BY m.species&quot; examples/iris.csv examples/irismeta.csv
</pre>
<p>Group rows by one column:</p> 
<pre>csvsql --query &quot;SELECT * FROM 'dummy3' GROUP BY a&quot; examples/dummy3.csv
</pre>
<p>Concatenate two columns:</p> 
<pre>csvsql --query &quot;SELECT a || b FROM 'dummy3'&quot; --no-inference examples/dummy3.csv
</pre>
<p>If a column contains null values, you must <b>COALESCE</b> the column:</p> 
<pre>csvsql --query &quot;SELECT a || COALESCE(b, '') FROM 'sort_ints_nulls'&quot; --no-inference examples/sort_ints_nulls.csv
</pre>
<p>The <b>UPDATE</b> SQL statement produces no output. Remember to <b>SELECT</b> the columns and rows you want:</p> 
<pre>csvsql --query &quot;UPDATE 'dummy3' SET a = 'foo'; SELECT * FROM 'dummy3'&quot; examples/dummy3.csv
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
