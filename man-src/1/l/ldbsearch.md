---

title: "ldbsearch(1)"
name: "ldbsearch"
section: "1"
letter: "l"
url: "/docs/linux/man/1-ldbsearch/"
description: "ldbsearch – Search for records in a LDB database"
---

<p>ldbsearch – Search for records in a LDB database</p> <h2>SYNOPSIS</h2>
<pre><code>ldbsearch [-h] [-s base|one|sub] [-b basedn] [-i] [-H LDB-URL] [expression] [attributes]</code></pre><h2>DESCRIPTION</h2>
<p>ldbsearch searches a LDB database for records matching the specified expression (see the <a href="/docs/linux/man/1-ldapsearch/">ldapsearch</a>(1) manpage for a description of the expression format). For each record, the specified attributes are printed.</p> <h2>OPTIONS</h2>
<p>-h</p>
<p>Show list of available options.</p>
<p>-H &lt;ldb-url&gt;</p>
<p>LDB URL to connect to. See <a href="/docs/linux/man/3-ldb/">ldb</a>(3) for details.</p>
<p>-s one|sub|base</p>
<p>Search scope to use. One-level, subtree or base.</p>
<p>-i</p>
<p>Read search expressions from stdin.</p>
<p>-b basedn</p>
<p>Specify Base DN to use.</p> <h2>ENVIRONMENT</h2>
<p>LDB_URL</p>
<p>LDB URL to connect to (can be overridden by using the -H command-line option.)</p> <h2>VERSION</h2>
<p>This man page is correct for version 1.1 of LDB.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-ldb/">ldb</a>(3), <a href="/docs/linux/man/1-ldbedit/">ldbedit</a>(1)</p> <h2>AUTHOR</h2>
<p>ldb was written by <b>Andrew Tridgell</b>[1].</p>
<p>If you wish to report a problem or make a suggestion then please see the <b>http://ldb.samba.org/</b> web site for current contact and maintainer information.</p>
<p>This manpage was written by Jelmer Vernooij.</p> <h2>NOTES</h2>
<dl> 
<dt> 1.</dt> 
<dd>Andrew Tridgell</dd>
</dl>
<p>https://www.samba.org/~tridge/</p>
