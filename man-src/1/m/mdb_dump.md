---

title: "mdb_dump(1)"
name: "mdb_dump"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb_dump/"
description: "mdb_dump – LMDB environment export tool"
---

<p>mdb_dump – LMDB environment export tool</p> <h2>SYNOPSIS</h2>
<pre><code>mdb_dump [-V] [-f file] [-l] [-n] [-p] [-a | -s subdb] envpath</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mdb_dump</b> utility reads a database and writes its contents to the standard output using a portable flat-text format understood by the <b><a href="/docs/linux/man/1-mdb_load/">mdb_load</a></b>(1) utility.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Write the library version number to the standard output, and exit.</dd> 
<dt><b>-f</b> file</dt> 
<dd>Write to the specified file instead of to the standard output.</dd> 
<dt><b>-l</b></dt> 
<dd>List the databases stored in the environment. Just the names will be listed, no data will be output.</dd> 
<dt><b>-n</b></dt> 
<dd>Dump an LMDB database which does not use subdirectories.</dd> 
<dt><b>-p</b></dt> 
<dd>If characters in either the key or data items are printing characters (as defined by <a href="/docs/linux/man/3-isprint/">isprint</a>(3)), output them directly. This option permits users to use standard text editors and tools to modify the contents of databases. <p>Note: different systems may have different notions about what characters are considered printing characters, and databases dumped in this manner may be less portable to external systems.</p> </dd> 
<dt><b>-a</b></dt> 
<dd>Dump all of the subdatabases in the environment.</dd> 
<dt><b>-s</b> subdb</dt> 
<dd>Dump a specific subdatabase. If no database is specified, only the main database is dumped.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is zero if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p>
<p>Dumping databases that use user-defined comparison functions will output records with the ordering imposed by those comparison functions. If <b>mdb_load</b> is invoked without including the <b>-a</b> option when reloading those records, the new databases will likely be damaged beyond repair, permitting neither record storage nor retrieval.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb_load/">mdb_load</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Howard Chu of Symas Corporation &lt;http://www.symas.com&gt;</p>
