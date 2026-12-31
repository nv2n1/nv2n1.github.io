---

title: "mdb-prop(1)"
name: "mdb-prop"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-prop/"
description: "mdb-prop – Get properties list from MDB database"
---

<p><b>mdb-prop </b>- Get properties list from MDB database <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-prop database name [propcol]
mdb-prop --version</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-prop</b> is a utility program distributed with MDB Tools.</p>
<p>Print a properties list from an MDB <i>database</i>.</p>
<p><i>name</i> is the <i>name</i> of the table, querry, or other object.</p>
<p><i>propcol</i> is the <i>name</i> of the system table MSysObjects' column containing properties. It defaults to LvProp.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>--version</b></b></dt> 
<dd>Print the mdbtools version and exit.</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) file. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of options:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* options</li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The <b>mdb-prop</b> utility was written by Brian Bruns.</p>
