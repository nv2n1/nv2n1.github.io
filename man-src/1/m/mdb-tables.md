---

title: "mdb-tables(1)"
name: "mdb-tables"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-tables/"
description: "mdb-tables – Get listing of tables in an MDB database"
---

<p><b>mdb-tables </b>- Get listing of tables in an MDB database <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-tables [-S] [-1 | -d delim] [-t form|table|macro|systable|report|query|linkedtable|module|relationship|dbprop|any|all] [-T] database
mdb-tables -h|--help
mdb-tables --version</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-tables</b> is a utility program distributed with MDB Tools.</p>
<p>It produces a list of tables contained within an MDB <i>database</i> in a format suitable for use in shell scripts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-S</b>, <b>--system</b></b></dt> 
<dd>Show system tables. System tables are generally those beginning with 'MSys'.</dd> 
<dt><b><b>-1</b>, <b>--single-column</b></b></dt> 
<dd>Specifies that the tables should be listed 1 per line. This is equivalent to --<i>delim</i> 0</dd> 
<dt><b><b>-d</b>, <b>--delimiter</b> <i>delim</i></b></dt> 
<dd>Specifies an alternative delimiter. If no delimiter is specified, table names will be delimited by a tab character, or by newline if the <b>-1</b> option was specified.</dd> 
<dt><b><b>-t</b>, <b>--type</b> type</b></dt> 
<dd>Filters entries to show alternate types. Autorized values are form, table, macro, systable, report, query, linkedtable, module, relationship, dbprop, any, and all. Default value is table.</dd> 
<dt><b><b>-T</b>, <b>--showtype</b></b></dt> 
<dd>Display the entry type indentifier before each entry.</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the mdbtools version and exit.</dd>
</dl>  <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) file. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of options:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* options</li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul> <h2>HISTORY</h2>
<p><b>mdb-tables</b> first appeared in MDB Tools 0.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The <b>mdb-tables</b> utility was written by Brian Bruns.</p> <h2>BUGS</h2>
<dl> 
<dt><b>Access allows for tables to have spaces embedded in the table name.</b></dt> 
<dd>You must specify a delimiter (<b>-d</b>) if you intend on piping the output of <b>mdb-tables</b> to a program such as awk or cut.</dd>
</dl>
