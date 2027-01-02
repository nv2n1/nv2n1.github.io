---
title: "csvclean(1)"
name: "csvclean"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvclean/"
description: "csvclean – csvclean Documentation"
---

<p>csvclean – csvclean Documentation</p> <h2>DESCRIPTION</h2>
<p>Reports and fixes common errors in a CSV file.</p> <h3>Checks</h3> <ul> <li>Reports rows that have a different number of columns than the header row, if the <b>--length-mismatch</b> option is set.</li> <li>Reports columns that are empty, if the <b>--empty-columns</b> option is set.</li>
</ul><p><b>TIP:</b></p> <p>Enable all checks with <b>--enable-all-checks</b> (<b>-a</b>).</p><h3>Fixes</h3> <dl> 
<dt>•</dt> 
<dd>If a CSV has unquoted cells that contain line breaks, like:</dd>
</dl> 
<pre>id,address,country
1,1 Main St
Springfield,US
2,123 Acadia Avenue
London,GB
</pre>
<p>Use <b>--join-short-rows</b> to attempt to correct the errors by merging short rows into a single row:</p> 
<pre>id,address,country
1,&quot;1 Main St
Springfield&quot;,US
2,&quot;123 Acadia Avenue
London&quot;,GB
</pre>
<p>To change the string used to join the lines, use <b>--separator</b>. For example, with <b>--separator &quot;, &quot;</b>:</p> 
<pre>id,address,country
1,&quot;1 Main St, Springfield&quot;,US
2,&quot;123 Acadia Avenue, London&quot;,GB
</pre>
<dl> 
<dt>•</dt> 
<dd>If a CSV has missing delimiters, like:</dd>
</dl> 
<pre>id,name,country
1,Alice
2,Bob,CA
</pre>
<p>You can add the missing delimiters with <b>--fill-short-rows</b>:</p> 
<pre>id,name,country
1,Alice,
2,Bob,CA
</pre>
<p><b>TIP:</b></p> <p><i>csvcut</i> without options also adds missing delimiters!</p><p>To change the value used to fill short rows, use <b>--fillvalue</b>. For example, with <b>--fillvalue &quot;US&quot;</b>:</p> 
<pre>id,name,country
1,Alice,US
2,Bob,CA
</pre>
<p><b>SEE ALSO:</b></p> <p><b>--header-normalize-space</b> under <i>Usage</i>.</p><p><b>NOTE:</b></p> <p>Every csvkit tool does the following:</p>
<ul> <li>Removes optional quote characters, unless the <i>--quoting</i> (<i>-u</i>) option is set to change this behavior</li> <li>Changes the field delimiter to a comma, if the input delimiter is set with the <i>--delimiter</i> (<i>-d</i>) or <i>--tabs</i> (<i>-t</i>) options</li> <li>Changes the record delimiter to a line feed (LF or <b>\n</b>)</li> <li>Changes the quote character to a double-quotation mark, if the character is set with the <i>--quotechar</i> (<i>-q</i>) option</li> <li>Changes the character encoding to UTF-8, if the input encoding is set with the <i>--encoding</i> (<i>-e</i>) option</li>
</ul>
<h3>Output</h3>
<p><b>csvclean</b> attempts to make the selected fixes. Then:</p> <ul> <li>If the <b>--omit-error-rows</b> option is set, <b>only</b> rows that pass the selected checks are written to standard output. If not, <b>all</b> rows are written to standard output.</li> <li>If any checks are enabled, <b>error</b> rows along with line numbers and descriptions are written to standard error. If there are error rows, the exit code is 1.</li>
</ul><h3>Usage</h3> 
<pre>usage: csvclean [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
                [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-S] [-H]
                [-K SKIP_LINES] [-v] [-l] [--zero] [-V]
                [FILE]
Fix common errors in a CSV file.
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  --length-mismatch     Report data rows that are shorter or longer than the
                        header row.
  --empty-columns       Report empty columns as errors.
  -a, --enable-all-checks
                        Enable all error reporting.
  --omit-error-rows     Omit data rows that contain errors, from standard
                        output.
  --label LABEL         Add a &quot;label&quot; column to standard error. Useful in
                        automated workflows. Use &quot;-&quot; to default to the input
                        filename.
  --header-normalize-space
                        Strip leading and trailing whitespace and replace
                        sequences of whitespace characters by a single space
                        in the header.
  --join-short-rows     Merges short rows into a single row.
  --separator SEPARATOR
                        The string with which to join short rows. Defaults to
                        a newline.
  --fill-short-rows     Fill short rows with the missing cells.
  --fillvalue FILLVALUE
                        The value with which to fill short rows. Defaults to
                        none.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p> <h2>EXAMPLES</h2>
<p>Test a file with data rows that are shorter and longer than the header row:</p> 
<pre>$ csvclean examples/bad.csv 2&gt; errors.csv
column_a,column_b,column_c
0,mixed types.... uh oh,17
$ cat errors.csv
line_number,msg,column_a,column_b,column_c
1,&quot;Expected 3 columns, found 4 columns&quot;,1,27,,I'm too long!
2,&quot;Expected 3 columns, found 2 columns&quot;,,I'm too short!
</pre>
<p><b>NOTE:</b></p> <p>If any data rows are longer than the header row, you need to add columns manually: for example, by adding one or more delimiters (<b>,</b>) to the end of the header row. <b>csvclean</b> can't do this, because it is designed to work with standard input, and correcting an error at the start of the CSV data based on an observation later in the CSV data would require holding all the CSV data in memory – which is not an option for large files.</p><p>Test a file with empty columns:</p> 
<pre>$ csvclean --empty-columns examples/test_empty_columns.csv 2&gt; errors.csv
a,b,c,,
a,,,,
,,c,,
,,,,
$ cat errors.csv
line_number,msg,a,b,c,,
1,&quot;Empty columns named 'b', '', ''! Try: csvcut -C 2,4,5&quot;,,,,,
</pre>
<p>Use <i>csvcut</i> to exclude the empty columns:</p> 
<pre>$ csvcut -C 2,4,5 examples/test_empty_columns.csv
a,c
a,
,c
,
</pre>
<p>To change the line ending from line feed (LF or <b>\n</b>) to carriage return and line feed (CRLF or <b>\r\n</b>) use:</p> 
<pre>csvformat -M $'\r\n' examples/dummy.csv
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
