---

title: "mdb-ver(1)"
name: "mdb-ver"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb-ver/"
description: "mdb-ver – Return the format of a given MDB database."
---

<p><b>mdb-ver </b>- Return the format of a given MDB database. <b></b></p> <h2>SYNOPSIS</h2>
<pre><code>mdb-ver database
mdb-ver -h|--help
mdb-ver -M|--version</code></pre><h2>DESCRIPTION</h2>
<p><b>mdb-ver</b> is a utility program distributed with MDB Tools.</p>
<p>It will return a single line of output corresponding to the program that produced the file: 'JET3' (for files produced by Access 97), 'JET4' (Access 2000, XP and 2003), 'ACE12' (Access 2007), 'ACE14' (Access 2010), 'ACE15' (Access 2013), or 'ACE16' (Access 2016).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b><b>-M</b>, <b>--version</b></b></dt> 
<dd>Print the version of mdbtools (rather than the MDB file) and exit.</dd>
</dl> <h2>NOTES</h2>
<p>Access changed its format between Jet 3 used in Access 97 and Jet 4 used for Access 2000 and XP. The nature of the changes included moving the page size from 2K to 4K and added support for unicode. MDB Tools actively supports both formats. Newer version are very much like Jet4.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>MDB_JET3_CHARSET</b></dt> 
<dd>Defines the charset of the input JET3 (access 97) file. Default is CP1252. See <b><a href="/docs/linux/man/1-iconv/">iconv</a></b>(1).</dd> 
<dt><b>MDBICONV</b></dt> 
<dd>Defines the output charset. Default is UTF-8. mdbtools must have been compiled with iconv.</dd> 
<dt><b>MDBOPTS</b></dt> 
<dd>Colon-separated list of options:</dd>
</dl> <ul> <li>debug_like</li> <li>debug_write</li> <li>debug_usage</li> <li>debug_ole</li> <li>debug_row</li> <li>debug_props</li> <li>debug_all is a shortcut for all debug_* options</li> <li>no_memo (deprecated; has no effect)</li> <li>use_index (experimental; requires libmswstr)</li>
</ul> <h2>HISTORY</h2>
<p><b>mdb-ver</b> first appeared in MDB Tools 0.4.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb-array/">mdb-array</a></b>(1) <b>mdb-count</b>(1) <b><a href="/docs/linux/man/1-mdb-export/">mdb-export</a></b>(1) <b><a href="/docs/linux/man/1-mdb-header/">mdb-header</a></b>(1) <b><a href="/docs/linux/man/1-mdb-hexdump/">mdb-hexdump</a></b>(1) <b>mdb-import</b>(1) <b>mdb-json</b>(1) <b><a href="/docs/linux/man/1-mdb-parsecsv/">mdb-parsecsv</a></b>(1) <b><a href="/docs/linux/man/1-mdb-prop/">mdb-prop</a></b>(1) <b>mdb-queries</b>(1) <b><a href="/docs/linux/man/1-mdb-schema/">mdb-schema</a></b>(1) <b><a href="/docs/linux/man/1-mdb-sql/">mdb-sql</a></b>(1) <b><a href="/docs/linux/man/1-mdb-tables/">mdb-tables</a></b>(1)</p> <h2>AUTHORS</h2>
<p>The <b>mdb-ver</b> utility was written by Brian Bruns.</p> <h2>BUGS</h2>
<p><b>mdb-ver</b> does minimal checking on the validity of a file. It is possbile for it to misidentify a non-MDB file.</p>
<p><b>mdb-ver</b> does not recognize Access 2.0 (Jet 2).</p>
