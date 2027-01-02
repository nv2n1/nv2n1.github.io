---
title: "csvlook(1)"
name: "csvlook"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvlook/"
description: "csvlook – csvlook Documentation"
---

<p>csvlook – csvlook Documentation</p> <h2>DESCRIPTION</h2>
<p>Renders a CSV to the command line in a Markdown-compatible, fixed-width format:</p> 
<pre>usage: csvlook [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
               [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-L LOCALE]
               [-S] [--blanks] [--null-value NULL_VALUES [NULL_VALUES ...]]
               [--date-format DATE_FORMAT] [--datetime-format DATETIME_FORMAT]
               [-H] [-K SKIP_LINES] [-v] [-l] [--zero] [-V]
               [--max-rows MAX_ROWS] [--max-columns MAX_COLUMNS]
               [--max-column-width MAX_COLUMN_WIDTH]
               [--max-precision MAX_PRECISION] [--no-number-ellipsis]
               [-y SNIFF_LIMIT] [-I]
               [FILE]
Render a CSV file in the console as a Markdown-compatible, fixed-width table.
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  --max-rows MAX_ROWS   The maximum number of rows to display before
                        truncating the data.
  --max-columns MAX_COLUMNS
                        The maximum number of columns to display before
                        truncating the data.
  --max-column-width MAX_COLUMN_WIDTH
                        Truncate all columns to at most this width. The
                        remainder will be replaced with ellipsis.
  --max-precision MAX_PRECISION
                        The maximum number of decimal places to display. The
                        remainder will be replaced with ellipsis.
  --no-number-ellipsis  Disable the ellipsis if --max-precision is exceeded.
  -y SNIFF_LIMIT, --snifflimit SNIFF_LIMIT
                        Limit CSV dialect sniffing to the specified number of
                        bytes. Specify &quot;0&quot; to disable sniffing entirely, or
                        &quot;-1&quot; to sniff the entire file.
  -I, --no-inference    Disable type inference (and --locale, --date-format,
                        --datetime-format, --no-leading-zeroes) when parsing
                        the input.
</pre>
<p>If a table is too wide to display properly try piping the output to <b>less -S</b> or truncating it using <i>csvcut</i>.</p>
<p>If the table is too long, try filtering it down with grep or piping the output to <b>less</b>.</p>
<p>See also: <i>Arguments common to all tools</i>.</p>
<p><b>NOTE:</b></p> <p>The fractional part of a decimal numeral is always truncated. To control this truncation, use <b>--no-inference</b> along with <b>--max-column-width</b>.</p><h2>EXAMPLES</h2>
<p>Basic use:</p> 
<pre>csvlook examples/testfixed_converted.csv
</pre>
<p>This tool is especially useful as a final operation when piping through other tools:</p> 
<pre>csvcut -c 9,1 examples/realdata/FY09_EDU_Recipients_by_State.csv | csvlook
</pre>
<p>If a data row contains more cells than the header row, csvlook will error. Use <i>csvclean</i> to remove such rows.</p>
<p>To ignore the extra cells, instead:</p> 
<pre>csvcut -C &quot;&quot; examples/bad.csv | csvlook
</pre>
<p>If these rows are at the top of the file (for example, copyright notices), you can skip the rows:</p> 
<pre>csvlook --skip-lines 1 examples/bad.csv
</pre>
<p>This error can also occur if csvlook incorrectly deduces (&quot;sniffs&quot;) the CSV format. To disable CSV sniffing, set <b>--snifflimit 0</b> and then, if necessary, set the <b>--delimiter</b> and <b>--quotechar</b> options yourself. Or, set <b>--snifflimit -1</b> to use the entire file as the sample, instead of the first 1024 bytes.</p> <h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
