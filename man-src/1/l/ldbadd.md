---

title: "ldbadd(1)"
name: "ldbadd"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldbadd/"
description: "ldbadd – Command-line utility for adding records to an LDB"
---

<p>ldbadd – Command-line utility for adding records to an LDB</p> <h2>SYNOPSIS</h2>
<pre><code>ldbadd [-h] [-H LDB-URL] [ldif-file1] [ldif-file2] [...]</code></pre><h2>DESCRIPTION</h2>
<p>ldbadd adds records to an <a href="/docs/linux/man/3-ldb/">ldb</a>(3) database. It reads the <a href="/docs/linux/man/5-ldif/">ldif</a>(5) files specified on the command line and adds the records from these files to the LDB database, which is specified by the -H option or the LDB_URL environment variable.</p>
<p>If - is specified as a ldb file, the ldif input is read from standard input.</p> <h2>OPTIONS</h2>
<p>-h</p>
<p>Show list of available options.</p>
<p>-H &lt;ldb-url&gt;</p>
<p>LDB URL to connect to. See <a href="/docs/linux/man/3-ldb/">ldb</a>(3) for details.</p> <h2>ENVIRONMENT</h2>
<p>LDB_URL</p>
<p>LDB URL to connect to (can be overridden by using the -H command-line option.)</p> <h2>VERSION</h2>
<p>This man page is correct for version 1.1 of LDB.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ldb/">ldb</a>(3), ldbmodify, ldbdel, <a href="/docs/linux/man/5-ldif/">ldif</a>(5)</p> <h2>AUTHOR</h2>
<p>ldb was written by <b>Andrew Tridgell</b>[1].</p>
<p>If you wish to report a problem or make a suggestion then please see the <b>http://ldb.samba.org/</b> web site for current contact and maintainer information.</p>
<p>This manpage was written by Jelmer Vernooij.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Andrew Tridgell</dd>
</dl>
<p>https://www.samba.org/~tridge/</p>
