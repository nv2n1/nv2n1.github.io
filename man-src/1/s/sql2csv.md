---
title: "sql2csv(1)"
name: "sql2csv"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sql2csv/"
description: "sql2csv – sql2csv Documentation"
---

<p>sql2csv – sql2csv Documentation</p> <h2>DESCRIPTION</h2>
<p>Executes arbitrary commands against a SQL database and outputs the results as a CSV:</p> 
<pre>usage: sql2csv [-h] [-v] [-l] [-V] [--db CONNECTION_STRING] [--query QUERY]
               [-e ENCODING] [-H]
               [FILE]
Execute a SQL query on a database and output the result to a CSV file.
positional arguments:
  FILE                  The file to use as the SQL query. If FILE and --query
                        are omitted, the query is piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  --db CONNECTION_STRING
                        A SQLAlchemy connection string to connect to a
                        database.
  --engine-option ENGINE_OPTION ENGINE_OPTION
                        A keyword argument to SQLAlchemy's create_engine(), as
                        a space-separated pair. This option can be specified
                        multiple times. For example: thick_mode True
  --execution-option EXECUTION_OPTION EXECUTION_OPTION
                        A keyword argument to SQLAlchemy's
                        execution_options(), as a space-separated pair. This
                        option can be specified multiple times. For example:
                        stream_results True
  --query QUERY         The SQL query to execute. Overrides FILE and STDIN.
  -e ENCODING, --encoding ENCODING
                        Specify the encoding of the input query file.
  -H, --no-header-row   Do not output column names.
</pre>
<h2>EXAMPLES</h2>
<p>Load sample data into a table using <i>csvsql</i> and then query it using <i>sql2csv</i>:</p> 
<pre>csvsql --db &quot;sqlite:///dummy.db&quot; --tables &quot;test&quot; --insert examples/dummy.csv
sql2csv --db &quot;sqlite:///dummy.db&quot; --query &quot;select * from test&quot;
</pre>
<p>Load data about financial aid recipients into PostgreSQL. Then find the three states that received the most, while also filtering out empty rows:</p> 
<pre>createdb recipients
csvsql --db &quot;postgresql:///recipients&quot; --tables &quot;fy09&quot; --insert examples/realdata/FY09_EDU_Recipients_by_State.csv
sql2csv --db &quot;postgresql:///recipients&quot; --query &quot;select * from fy09 where \&quot;State Name\&quot; != '' order by fy09.\&quot;TOTAL\&quot; limit 3&quot;
</pre>
<p>You can even use it as a simple SQL calculator (in this example an in-memory SQLite database is used as the default):</p> 
<pre>sql2csv --query &quot;select 300 * 47 % 14 * 27 + 7000&quot;
</pre>
<p>The connection string <i>accepts parameters</i>. For example, to set the encoding of a MySQL database:</p> 
<pre>sql2csv --db 'mysql://user:pass@host/database?charset=utf8' --query &quot;SELECT myfield FROM mytable&quot;
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
