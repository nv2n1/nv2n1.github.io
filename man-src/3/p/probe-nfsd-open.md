---
title: "probe::nfsd.open(3)"
name: "probe-nfsd-open"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-open/"
description: "probe::nfsd.open – NFS server opening a file for client"
---

<p>probe::nfsd.open – NFS server opening a file for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.open </code></pre><h2>VALUES</h2>
<p><i>access</i></p>
<p>indicates the type of open (read/write/commit/readdir...)</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>type</i></p>
<p>type of file (regular file or dir)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>
