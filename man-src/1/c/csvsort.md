---
title: "csvsort(1)"
name: "csvsort"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvsort/"
description: "csvsort – csvsort Documentation"
---

<p>csvsort – csvsort Documentation</p> <h2>DESCRIPTION</h2>
<p>Sort CSV files. Like the Unix &quot;sort&quot; command, but for tabular data:</p> 
<pre>usage: csvsort [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
               [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-L LOCALE]
               [-S] [--blanks] [--null-value NULL_VALUES [NULL_VALUES ...]]
               [--date-format DATE_FORMAT] [--datetime-format DATETIME_FORMAT]
               [-H] [-K SKIP_LINES] [-v] [-l] [--zero] [-V] [-n] [-c COLUMNS]
               [-r] [-i] [-y SNIFF_LIMIT] [-I]
               [FILE]
Sort CSV files. Like the Unix &quot;sort&quot; command, but for tabular data.
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  -n, --names           Display column names and indices from the input CSV
                        and exit.
  -c COLUMNS, --columns COLUMNS
                        A comma-separated list of column indices, names or
                        ranges to sort by, e.g. &quot;1,id,3-5&quot;. Defaults to all
                        columns.
  -r, --reverse         Sort in descending order.
  -i, --ignore-case     Perform case-independent sorting.
  -y SNIFF_LIMIT, --snifflimit SNIFF_LIMIT
                        Limit CSV dialect sniffing to the specified number of
                        bytes. Specify &quot;0&quot; to disable sniffing entirely, or
                        &quot;-1&quot; to sniff the entire file.
  -I, --no-inference    Disable type inference (and --locale, --date-format,
                        --datetime-format, --no-leading-zeroes) when parsing
                        the input.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p>
<p><b>NOTE:</b></p> <p>If your file is large, try <b>sort -t, file.csv</b> instead.</p><h2>EXAMPLES</h2>
<p>Sort the veteran's education benefits table by the &quot;TOTAL&quot; column:</p> 
<pre>csvsort -c 9 examples/realdata/FY09_EDU_Recipients_by_State.csv
</pre>
<p>View the five states with the most individuals claiming veteran's education benefits:</p> 
<pre>csvcut -c 1,9 examples/realdata/FY09_EDU_Recipients_by_State.csv | csvsort -r -c 2 | head -n 5
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
