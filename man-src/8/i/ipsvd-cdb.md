---
title: "ipsvd-cdb(8)"
name: "ipsvd-cdb"
section: "8"
letter: "i"
url: "/docs/linux/man/8-ipsvd-cdb/"
description: "ipsvd-cdb – create constant database from ipsvd instructions directory"
---

<p>ipsvd-cdb – create constant database from ipsvd instructions directory</p> <h2>SYNOPSIS</h2>
<pre><code>ipsvd-cdb cdb cdb.tmp dir</code></pre><h2>DESCRIPTION</h2>
<p><b>ipsvd-cdb</b> scans the directory <i>dir</i>, and compiles all relevant information for an internet protocol service daemon, <b>ipsvd</b>(7), into the newly created constant database <i>cdb.tmp</i>. If <i>cdb.tmp</i> exists, it will be destroyed. <b>ipsvd-cdb</b> then renames <i>cdb.tmp</i> to <i>cdb</i>. If <i>cdb</i> exists, it will be destroyed.</p>
<p><b>ipsvd-cdb</b> skips filenames starting with two dots.</p>
<p>If <b>ipsvd-cdb</b> has trouble building the constant database, it exits with an error message, and leaves <i>cdb</i> unchanged.</p> <h2>SEE ALSO</h2>
<p>ipsvd(7), tcpsvd(8), sslsvd(8), udpsvd(8), ipsvd-instruct(5)</p>
<p>http://smarden.org/ipsvd/</p> <h2>AUTHOR</h2>
<p>Gerrit Pape &lt;pape@smarden.org&gt;</p>
