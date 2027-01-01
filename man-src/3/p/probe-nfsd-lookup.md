---
title: "probe::nfsd.lookup(3)"
name: "probe-nfsd-lookup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-lookup/"
description: "probe::nfsd.lookup – NFS server opening or searching file for a file for client"
---

<p>probe::nfsd.lookup – NFS server opening or searching file for a file for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.lookup </code></pre><h2>VALUES</h2>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>filename</i></p>
<p>file name</p>
<p><i>filelen</i></p>
<p>the length of file name</p>
<p><i>fh</i></p>
<p>file handle of parent dir(the first part is the length of the file handle)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>
