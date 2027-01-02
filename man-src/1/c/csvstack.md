---
title: "csvstack(1)"
name: "csvstack"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csvstack/"
description: "csvstack – csvstack Documentation"
---

<p>csvstack – csvstack Documentation</p> <h2>DESCRIPTION</h2>
<p>Stack up the rows from multiple CSV files, optionally adding a grouping value to each row:</p> 
<pre>usage: csvstack [-h] [-d DELIMITER] [-t] [-q QUOTECHAR] [-u {0,1,2,3}] [-b]
                [-p ESCAPECHAR] [-z FIELD_SIZE_LIMIT] [-e ENCODING] [-S] [-H]
                [-K SKIP_LINES] [-v] [-l] [--zero] [-V] [-g GROUPS]
                [-n GROUP_NAME] [--filenames]
                [FILE [FILE ...]]
Stack up the rows from multiple CSV files, optionally adding a grouping value.
positional arguments:
  FILE                  The CSV file(s) to operate on. If omitted, will accept
                        input as piped data via STDIN.
optional arguments:
  -h, --help            show this help message and exit
  -g GROUPS, --groups GROUPS
                        A comma-separated list of values to add as &quot;grouping
                        factors&quot;, one per CSV being stacked. These are added
                        to the output as a new column. You may specify a name
                        for the new column using the -n flag.
  -n GROUP_NAME, --group-name GROUP_NAME
                        A name for the grouping column, e.g. &quot;year&quot;. Only used
                        when also specifying -g.
  --filenames           Use the filename of each input file as its grouping
                        value. When specified, -g will be ignored.
</pre>
<p>See also: <i>Arguments common to all tools</i>.</p>
<p><b>WARNING:</b></p> <p>If you redirect output to an input file like <b>csvstack file.csv &gt; file.csv</b>, the file will grow indefinitely.</p><h2>EXAMPLES</h2>
<p>Join a set of files for different years:</p> 
<pre>csvstack -g 2009,2010 examples/realdata/FY09_EDU_Recipients_by_State.csv examples/realdata/Datagov_FY10_EDU_recp_by_State.csv
</pre>
<p>Add a single column to the left of a CSV:</p> 
<pre>csvstack -n NEWCOL -g &quot;&quot; examples/dummy.csv
</pre>
<h2>AUTHOR</h2>
<p>Christopher Groskopf and contributors</p> <h2>COPYRIGHT</h2>
<p>2016, Christopher Groskopf and James McKinney</p>
