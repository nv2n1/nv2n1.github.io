---

title: "ldbmodify(1)"
name: "ldbmodify"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldbmodify/"
description: "ldbmodify – Modify records in a LDB database"
---

<p>ldbmodify – Modify records in a LDB database</p> <h2>SYNOPSIS</h2>
<pre><code>ldbmodify [-H LDB-URL] [ldif-file]</code></pre><h2>DESCRIPTION</h2>
<p>ldbmodify changes, adds and deletes records in a LDB database. The changes that should be made to the LDB database are read from the specified LDIF-file. If - is specified as the filename, input is read from stdin.</p>
<p>For now, see <a href="/docs/linux/man/1-ldapmodify/">ldapmodify</a>(1) for details on the LDIF file format.</p> <h2>OPTIONS</h2>
<p>-H &lt;ldb-url&gt;</p>
<p>LDB URL to connect to. See <a href="/docs/linux/man/3-ldb/">ldb</a>(3) for details.</p> <h2>ENVIRONMENT</h2>
<p>LDB_URL</p>
<p>LDB URL to connect to (can be overridden by using the -H command-line option.)</p> <h2>VERSION</h2>
<p>This man page is correct for version 1.1 of LDB.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ldb/">ldb</a>(3), ldbedit</p> <h2>AUTHOR</h2>
<p>ldb was written by <b>Andrew Tridgell</b>[1].</p>
<p>If you wish to report a problem or make a suggestion then please see the <b>http://ldb.samba.org/</b> web site for current contact and maintainer information.</p>
<p>This manpage was written by Jelmer Vernooij.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Andrew Tridgell</dd>
</dl>
<p>https://www.samba.org/~tridge/</p>
