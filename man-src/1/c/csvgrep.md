---
title: "csvgrep(1)"
name: "csvgrep"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvgrep/"
description: "csvgrep – csvgrep Documentation"
---

<p>csvgrep – csvgrep Documentation</p> <h2>DESCRIPTION</h2>
<p>Filter tabular data to only those rows where certain columns contain a given value or match a regular expression:</p> 
<pre>usage: csvgrep [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
               [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-S] [-H]
               [-K SKIP_LINES] [-v] [-l] [--zero] [-V] [-n] [-c COLUMNS]
               [-m PATTERN] [-r REGEX] [-f MATCHFILE] [-i] [-a]
               [FILE]
Search CSV files. Like the Unix &quot;grep&quot; command, but for tabular data.
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  -n, --names           Display column names and indices from the input CSV
                        and exit.
  -c COLUMNS, --columns COLUMNS
                        A comma-separated list of column indices, names or
                        ranges to be searched, e.g. &quot;1,id,3-5&quot;.
  -m PATTERN, --match PATTERN
                        A string to search for.
  -r REGEX, --regex REGEX
                        A regular expression to match.
  -f MATCHFILE, --file MATCHFILE
                        A path to a file. For each row, if any line in the
                        file (stripped of line separators) is an exact match
                        of the cell value, the row matches.
  -i, --invert-match    Select non-matching rows, instead of matching rows.
  -a, --any-match       Select rows in which any column matches, instead of
                        all columns.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p>
<p>NOTE: Even though '-m', '-r', and '-f' are listed as &quot;optional&quot; arguments, you must specify one of them.</p> <h2>EXAMPLES</h2>
<p>Search for the row relating to Illinois:</p> 
<pre>csvgrep -c 1 -m ILLINOIS examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>Search for rows relating to states with names beginning with the letter &quot;I&quot;:</p> 
<pre>csvgrep -c 1 -r &quot;^I&quot; examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>Search for rows that do not contain an empty state cell:</p> 
<pre>csvgrep -c 1 -r &quot;^$&quot; -i examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>Perform a case-insensitive search:</p> 
<pre>csvgrep -c 1 -r &quot;(?i)illinois&quot; examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>Remove comment rows:</p> 
<pre>printf &quot;a,b\n1,2\n# a comment\n3,4&quot; | csvgrep --invert-match -c1 -r '^#'
</pre>
<p>Get the indices of the columns that contain matching text (<b>\x1e</b> is the <i>Record Separator (RS) character</i>):</p> 
<pre>csvgrep -m 22 -a -c 1- examples/realdata/FY09_EDU_Recipients_by_State.csv | csvformat -M $'\x1e' | xargs -d $'\x1e' -n1 sh -c 'echo $0 | csvcut -n' | grep 22
</pre>
<p><b>NOTE:</b></p> <p>This last example is not performant.</p><h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
