---
title: "csvpy(1)"
name: "csvpy"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvpy/"
description: "csvpy – csvpy Documentation"
---

<p>csvpy – csvpy Documentation</p> <h2>DESCRIPTION</h2>
<p>Loads a CSV file into a <b>agate.csv.Reader</b> object and then drops into a Python shell so the user can inspect the data however they see fit:</p> 
<pre>usage: csvpy [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
             [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-L LOCALE]
             [-S] [--blanks] [--null-value NULL_VALUES [NULL_VALUES ...]]
             [--date-format DATE_FORMAT] [--datetime-format DATETIME_FORMAT]
             [-H] [-K SKIP_LINES] [-v] [-l] [--zero] [-V] [--dict] [--agate]
             [--no-number-ellipsis] [-y SNIFF_LIMIT] [-I]
             [FILE]
Load a CSV file into a CSV reader and then drop into a Python shell.
positional arguments:
  FILE                  The CSV file to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  --dict                Load the CSV file into a DictReader.
  --agate               Load the CSV file into an agate table.
  --no-number-ellipsis  Disable the ellipsis if the max precision is exceeded.
  -y SNIFF_LIMIT, --snifflimit SNIFF_LIMIT
                        Limit CSV dialect sniffing to the specified number of
                        bytes. Specify &quot;0&quot; to disable sniffing entirely, or
                        &quot;-1&quot; to sniff the entire file.
  -I, --no-inference    Disable type inference (and --locale, --date-format,
                        --datetime-format, --no-leading-zeroes) when parsing
                        the input.
</pre>
<p>This tool will automatically use the IPython shell if it is installed, otherwise it will use the running Python shell.</p>
<p><b>NOTE:</b></p> <p>Due to platform limitations, csvpy does not accept file input as piped data via STDIN.</p><p>See also: <i>Arguments common to all tools</i>.</p> <h2>EXAMPLES</h2>
<p>Basic use:</p> 

<dl> 
<dt><b>$ csvpy examples/dummy.csv</b></dt> 
<dd>Welcome! &quot;examples/dummy.csv&quot; has been loaded in a reader object named &quot;reader&quot;. &gt;&gt;&gt; next(reader) ['a', 'b', 'c']</dd>
</dl><p>As a dictionary:</p> 
<pre>$ csvpy --dict examples/dummy.csv
Welcome! &quot;examples/dummy.csv&quot; has been loaded in a DictReader object named &quot;reader&quot;.
&gt;&gt;&gt; next(reader)
{'a': '1', 'c': '3', 'b': '2'}
</pre>
<p>As an agate table:</p> 
<pre>$ csvpy --agate examples/dummy.csv
Welcome! &quot;examples/dummy.csv&quot; has been loaded in a from_csv object named &quot;reader&quot;.
&gt;&gt;&gt; reader.print_table()
|    a | b | c |
| ---- | - | - |
| True | 2 | 3 |
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
