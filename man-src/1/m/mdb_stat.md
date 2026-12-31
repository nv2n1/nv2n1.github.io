---

title: "mdb_stat(1)"
name: "mdb_stat"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mdb_stat/"
description: "mdb_stat – LMDB environment status tool"
---

<p>mdb_stat – LMDB environment status tool</p> <h2>SYNOPSIS</h2>
<pre><code>mdb_stat [-V] [-e] [-f[f[f]]] [-n] [-r[r]] [-a | -s subdb] envpath</code></pre><h2>DESCRIPTION</h2>
<p>The <b>mdb_stat</b> utility displays the status of an LMDB environment.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-V</b></dt> 
<dd>Write the library version number to the standard output, and exit.</dd> 
<dt><b>-e</b></dt> 
<dd>Display information about the database environment.</dd> 
<dt><b>-f</b></dt> 
<dd>Display information about the environment freelist. If <b>-ff</b> is given, summarize each freelist entry. If <b>-fff</b> is given, display the full list of page IDs in the freelist.</dd> 
<dt><b>-n</b></dt> 
<dd>Display the status of an LMDB database which does not use subdirectories.</dd> 
<dt><b>-r</b></dt> 
<dd>Display information about the environment reader table. Shows the process ID, thread ID, and transaction ID for each active reader slot. The process ID and transaction ID are in decimal, the thread ID is in hexadecimal. The transaction ID is displayed as &quot;-&quot; if the reader does not currently have a read transaction open. If <b>-rr</b> is given, check for stale entries in the reader table and clear them. The reader table will be printed again after the check is performed.</dd> 
<dt><b>-a</b></dt> 
<dd>Display the status of all of the subdatabases in the environment.</dd> 
<dt><b>-s</b> subdb</dt> 
<dd>Display the status of a specific subdatabase.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>Exit status is zero if no errors occur. Errors result in a non-zero exit status and a diagnostic message being written to standard error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-mdb_copy/">mdb_copy</a></b>(1)</p> <h2>AUTHOR</h2>
<p>Howard Chu of Symas Corporation &lt;http://www.symas.com&gt;</p>
