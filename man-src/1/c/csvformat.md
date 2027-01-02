---
title: "csvformat(1)"
name: "csvformat"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvformat/"
description: "csvformat – csvformat Documentation"
---

<p>csvformat – csvformat Documentation</p> <h2>DESCRIPTION</h2>
<p>Convert a CSV file to a custom output format.:</p> 
<pre>usage: csvformat [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
                 [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING]
                 [-L LOCALE] [-S] [-H] [-K SKIP_LINES] [-v] [-l] [--zero] [-V]
                 [-E] [-D OUT_DELIMITER] [-T] [-A] [-Q OUT_QUOTECHAR]
                 [-U {0,1,2,3}] [-B] [-P OUT_ESCAPECHAR]
                 [-M OUT_LINETERMINATOR]
                 [FILE]
Convert a CSV file to a custom output format.
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  -E, --skip-header     Do not output a header row.
  -D OUT_DELIMITER, --out-delimiter OUT_DELIMITER
                        Delimiting character of the output file.
  -T, --out-tabs        Specify that the output file is delimited with tabs.
                        Overrides &quot;-D&quot;.
  -A, --out-asv         Specify that the output file is delimited with the
                        ASCII unit separator and record separator. Overrides
                        &quot;-T&quot;, &quot;-D&quot; and &quot;-M&quot;.
  -Q OUT_QUOTECHAR, --out-quotechar OUT_QUOTECHAR
                        Character used to quote strings in the output file.
  -U {0,1,2,3}, --out-quoting {0,1,2,3}
                        Quoting style used in the output file: 0 quote
                        minimal, 1 quote all, 2 quote non-numeric, 3 quote
                        none.
  -B, --out-no-doublequote
                        Whether or not double quotes are doubled in the output
                        file.
  -P OUT_ESCAPECHAR, --out-escapechar OUT_ESCAPECHAR
                        Character used to escape the delimiter in the output
                        file if --quoting 3 (&quot;Quote None&quot;) is specified and to
                        escape the QUOTECHAR if --out-no-doublequote is
                        specified.
  -M OUT_LINETERMINATOR, --out-lineterminator OUT_LINETERMINATOR
                        Character used to terminate lines in the output file.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p> <h2>EXAMPLES</h2>
<p>Convert a comma-separated file to a pipe-delimited file:</p> 
<pre>csvformat -D &quot;|&quot; examples/dummy.csv
</pre>
<p>Convert to carriage return line-endings:</p> 
<pre>csvformat -M $'\r' examples/dummy.csv
</pre>
<p>Convert to a tab-delimited file (TSV) with no doubling of double quotes:</p> 
<pre>printf 'key,value\n1,&quot;a &quot;&quot;quoted&quot;&quot; string&quot;' | csvformat -T -Q🐍
</pre>
<p>To avoid escaping quote characters when using <b>--quoting 3</b>, add <b>--out-quotechar &quot;&quot;</b>:</p> 
<pre>csvformat -u3 -U3 -Q🐍 examples/optional_quote_characters.csv
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
