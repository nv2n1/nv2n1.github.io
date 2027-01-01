---
title: "mdb-queries(1)"
name: "mdb-queries"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-queries/"
description: "mdb-queries – Get listing of tables in an MDB database"
---

<p><b>mdb-queries </b>- Get listing of tables in an MDB database <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-queries [-L] [-1] [-d delim] database query
mdb-queries --version
mdb-queries -h|--help</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-queries</b> is a utility program distributed with MDB Tools.</p>
<p>It produces a list of queries in the <i>database</i>, and dump the SQL associated with a specific <i>query</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-L</b>, <b>--list</b></b></dt> 
<dd>List queries in the <i>database</i> (default if no <i>query</i> name is passed)</dd> 
<dt><b><b>-1</b>, <b>--newline</b></b></dt> 
<dd>Use newline as the delimiter (used in conjunction with listing)</dd> 
<dt><b><b>-d</b>, <b>--delimiter</b> <i>delim</i></b></dt> 
<dd>Specify delimiter to use (defaults to space)</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the mdbtools version and exit</dd>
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
<p><b>mdb-queries</b> first appeared in MDB Tools 0.9.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The <b>mdb-queries</b> utility was written by Leonard Leblanc.</p>
