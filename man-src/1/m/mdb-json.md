---
title: "mdb-json(1)"
name: "mdb-json"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-json/"
description: "mdb-json – Export data in an MDB database table to JSON."
---

<p><b>mdb-json </b>- Export data in an MDB database table to JSON. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-json [-D fmt] [-T fmt] [-U] database table
mdb-json -h|--help
mdb-json --version</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-json</b> is a utility program distributed with MDB Tools.</p>
<p>It produces JSON output for the given <i>table</i>. Such output is suitable for parsing in a variety of languages.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-D</b>, <b>--date-format</b> <i>fmt</i></b></dt> 
<dd>Set the date format (see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for details).</dd> 
<dt><b><b>-T</b>, <b>--time-format</b> <i>fmt</i></b></dt> 
<dd>Set the date/time format (see <b><a href="/docs/linux/man/3-strftime/">strftime</a></b>(3) for details).</dd> 
<dt><b><b>-U</b>, <b>--no-unprintable</b></b></dt> 
<dd>Change unprintable characters to spaces (otherwise escaped as \u00XX).</dd> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the mdbtools version and exit.</dd>
</dl>  <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) file. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset to use for the SQL file. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of options:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* options</li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1)</p> <h2>HISTORY</h2>
<p><b>mdb-json</b> first appeared in MDB Tools 0.9.</p> <h2>AUTHORS</h2>
<p>The <b>mdb-json</b> utility was written by Ugo Di Girolamo. It is based on <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1).</p>
