---

title: "mdb-header(1)"
name: "mdb-header"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-header/"
description: "mdb-header – Write header file from an MDB database"
---

<p><b>mdb-header </b>- Write header file from an MDB database <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-header [database]</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-header</b> is a utility program distributed with MDB Tools.</p>
<p>It will dump the names and types of the tables and columns in an MDB <i>database</i> in a C header format.</p>
<p>It will create three files - types.h and dumptypes.[ch]</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) file. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of options:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* options</li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul> <h2>EXIT STATUS</h2>
<p><b>mdb-header</b> exits with error code 1 if there was anunsupported type.</p> <h2>FUTURE DIRECTIONS</h2>
<p><b>mdb-header</b> is deprecated. Soon, it will no longer be distributed.</p>
<p>It is the feeling of developers that it is not used, as C code generation is now usually replaced by more generic approaches, including libmdb calls and odbc.</p>
<p>However, should you find this tool useful, drop us a line at https://github.com/mdbtools/mdbtools/issues/197 and we'll consider maintaining it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The <b>mdb-header</b> utility was written by Brian Bruns.</p> <h2>BUGS</h2>
<p>Only a few types are currently supported.</p>
