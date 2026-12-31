---

title: "mdb-export(1)"
name: "mdb-export"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-export/"
description: "mdb-export – Export data in an MDB database table to CSV format."
---

<p><b>mdb-export </b>- Export data in an MDB database table to CSV format. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-export [--no-header] [--delimiter delim] [--row-delimiter delim] [[--no-quote] | [--quote char [--escape char]]] [--escape-invisible] [--date-format fmt] [--datetime-format fmt] [--bin strip|raw|octal|hex] [--boolean-words] database table
mdb-export --insert backend [--namespace prefix] [--batch-size int] database table
mdb-export -h|--help
mdb-export --version</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-export</b> is a utility program distributed with MDB Tools.</p>
<p>It produces a CSV (comma separated value) output for the given <i>table</i>. Such output is suitable for importation into databases or spreadsheets.</p>
<p>Used with <b>--insert</b>, it outputs SQL specific to <i>backend</i> dialect, including some constraints like NOT NULL and foreign keys.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-H</b>, <b>--no-header</b></b></dt> 
<dd>Suppress header row.</dd> 
<dt><b><b>-d</b>, <b>--delimiter</b> <i>delim</i></b></dt> 
<dd>Specify an alternative column delimiter. Default is , (comma).</dd> 
<dt><b><b>-R</b>, <b>--row-delimiter</b> <i>delim</i></b></dt> 
<dd>Specify a row delimiter. Default is \n (ASCII value 10).</dd> 
<dt><b><b>-Q</b>, <b>--no-quote</b></b></dt> 
<dd>Don't wrap text-like fields (text, memo, date) in quotes. If not specified text fiels will be surrounded by &quot; (double quote) characters.</dd> 
<dt><b><b>-q</b>, <b>--quote</b> <i>char</i></b></dt> 
<dd>Use <i>char</i> to wrap text-like fields. Default is &quot; (double quote).</dd> 
<dt><b><b>-X</b>, <b>--escape</b> <i>char</i></b></dt> 
<dd>Use <i>char</i> to escape quoted characters within a field. Default is doubling.</dd> 
<dt><b><b>-e</b>, <b>--escape-invisible</b></b></dt> 
<dd>Use C-style escaping for return (\r), tab (\t), line-feed (\n), and back-slash (\\) characters. Default is to leave as they are.</dd> 
<dt><b><b>-I</b>, <b>--insert</b> <i>backend</i></b></dt> 
<dd>INSERT statements (instead of CSV). You must specify which SQL <i>backend</i> dialect to use. Allowed values are: access, sybase, oracle, postgres, mysql and sqlite.</dd> 
<dt><b><b>-N</b>, <b>--namespace</b> <i>prefix</i></b></dt> 
<dd>Prefix identifiers with <i>prefix</i>.</dd> 
<dt><b><b>-S</b>, <b>--batch-size</b> <i>int</i></b></dt> 
<dd>Size of insert batches on supported platforms.</dd> 
<dt><b><b>-D</b>, <b>--date-format</b> <i>fmt</i></b></dt> 
<dd>Set the date format (see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for details.</dd> 
<dt><b><b>-T</b>, <b>--datetime-format</b> <i>fmt</i></b></dt> 
<dd>Set the date/time format (see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for details.</dd> 
<dt><b><b>-0</b>, <b>--null</b> <i>char</i></b></dt> 
<dd>Use <i>char</i> to represent a NULL value. <b>-b</b>, <b>--bin</b> strip|raw|octal|hex Binary export mode: strip binaries, export as-is, output \ooo style octal data or output \xx style hexadecimal data.</dd> 
<dt><b><b>-B</b>, <b>--boolean-words</b></b></dt> 
<dd>Use TRUE/FALSE in Boolean fields (default is 0/1).</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the mdbtools version and exit.</dd>
</dl> <h2>NOTES</h2>
<p>Most of the formatting options actually also works with <b>--insert</b>.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) file. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset to use for the SQL file. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of options:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* options</li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1)</p> <h2>HISTORY</h2>
<p><b>mdb-export</b> first appeared in MDB Tools 0.1.</p> <h2>AUTHORS</h2>
<p>The <b>mdb-export</b> utility was written by Brian Bruns.</p> <h2>BUGS</h2>
<p>Memo fields are allowed to contain a newline characters, the current program does nothing about this.</p>
