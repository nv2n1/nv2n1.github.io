---

title: "mdb-parsecsv(1)"
name: "mdb-parsecsv"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-parsecsv/"
description: "mdb-parsecsv – Convert CSV table dump into C file."
---

<p><b>mdb-parsecsv </b>- Convert CSV table dump into C file. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-parsecsv file</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-parsecsv</b> is a utility program distributed with MDB Tools.</p>
<p><b>mdb-parsecsv</b> takes a CSV <i>file</i> representing a database table, and converts it into a C array.</p> <h2>NOTES</h2>
<p>If the first argument does not exist as a <i>file</i>, <b>mdb-parsecsv</b> will look for the same filename with '.txt' appended.</p>
<p>The <i>file</i> extension is stripped, and the output written to the base name plus a '.c' extension.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) <i>file</i>. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset to use for the SQL <i>file</i>. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of options:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* options</li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul> <h2>FUTURE DIRECTIONS</h2>
<p><b>mdb-parsecsv</b> is deprecated. Soon, it will no longer be distributed.</p>
<p>It is the feeling of developers that it is not used, as C code generation is now usually replaced by more generic approaches, including libmdb calls and odbc.</p>
<p>However, should you find this tool useful, drop us a line at https://github.com/mdbtools/mdbtools/issues/197 and we'll consider maintaining it.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1) <b><a href="/docs/linux/man/1-mdb-ver/">mdb-ver</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The <b>mdb-parsecsv</b> utility was written by Brian Bruns.</p>
