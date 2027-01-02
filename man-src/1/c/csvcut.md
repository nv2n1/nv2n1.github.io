---
title: "csvcut(1)"
name: "csvcut"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvcut/"
description: "csvcut – csvcut Documentation"
---

<p>csvcut – csvcut Documentation</p> <h2>DESCRIPTION</h2>
<p>Filters and truncates CSV files. Like the Unix &quot;cut&quot; command, but for tabular data:</p> 
<pre>usage: csvcut [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
              [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-S] [-H]
              [-K SKIP_LINES] [-v] [-l] [--zero] [-V] [-n] [-c COLUMNS]
              [-C NOT_COLUMNS] [-x]
              [FILE]
Filter and truncate CSV files. Like the Unix &quot;cut&quot; command, but for tabular
data.
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  -n, --names           Display column names and indices from the input CSV
                        and exit.
  -c COLUMNS, --columns COLUMNS
                        A comma-separated list of column indices, names or
                        ranges to be extracted, e.g. &quot;1,id,3-5&quot;. Defaults to
                        all columns.
  -C NOT_COLUMNS, --not-columns NOT_COLUMNS
                        A comma-separated list of column indices, names or
                        ranges to be excluded, e.g. &quot;1,id,3-5&quot;. Defaults to no
                        columns. Ignores unknown columns.
  -x, --delete-empty-rows
                        After cutting, delete rows which are completely empty.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p>
<p><b>NOTE:</b></p> <p>csvcut does not implement row filtering, for this you should pipe data to <i>csvgrep</i>.</p><p><b>NOTE:</b></p> <p>If a data row is longer than the header row, its additional columns are truncated.</p><h2>EXAMPLES</h2> <h3>Print columns</h3>
<p>Print the indices and names of all columns:</p> 
<pre>$ csvcut -n examples/realdata/FY09_EDU_Recipients_by_State.csv
  1: State Name
  2: State Abbreviate
  3: Code
  4: Montgomery GI Bill-Active Duty
  5: Montgomery GI Bill- Selective Reserve
  6: Dependents' Educational Assistance
  7: Reserve Educational Assistance Program
  8: Post-Vietnam Era Veteran's Educational Assistance Program
  9: TOTAL
 10:
</pre>
<p>Print only the names of all columns, by removing the indices with the <b>cut</b> command:</p> 
<pre>$ csvcut -n examples/realdata/FY09_EDU_Recipients_by_State.csv | cut -c6-
State Name
State Abbreviate
Code
Montgomery GI Bill-Active Duty
Montgomery GI Bill- Selective Reserve
Dependents' Educational Assistance
Reserve Educational Assistance Program
Post-Vietnam Era Veteran's Educational Assistance Program
TOTAL
</pre>
<h3>Extract columns</h3>
<p>Extract the first and third columns:</p> 
<pre>csvcut -c 1,3 examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>Extract columns named &quot;TOTAL&quot; and &quot;State Name&quot; (in that order):</p> 
<pre>csvcut -c TOTAL,&quot;State Name&quot; examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>Extract a column that may not exist in all files:</p> 
<pre>echo d, | csvjoin examples/dummy.csv - | csvcut -c d
 echo d, | csvjoin examples/join_no_header_row.csv - | csvcut -c d
</pre>
<h3>Other</h3>
<p>Add line numbers to a file, making no other changes:</p> 
<pre>csvcut -l examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>Display a column's unique values:</p> 
<pre>csvcut -c 1 examples/realdata/FY09_EDU_Recipients_by_State.csv | sed 1d | sort | uniq
</pre>
<p>Or:</p> 
<pre>csvcut -c 1 examples/realdata/FY09_EDU_Recipients_by_State.csv | csvsql --query 'SELECT DISTINCT(&quot;State Name&quot;) FROM stdin'
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
