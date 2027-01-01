---
title: "probe::nfsd.unlink(3)"
name: "probe-nfsd-unlink"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-unlink/"
description: "probe::nfsd.unlink – NFS server removing a file or a directory for client"
---

<p>probe::nfsd.unlink – NFS server removing a file or a directory for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.unlink </code></pre><h2>VALUES</h2>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>type</i></p>
<p>file type (file or dir)</p>
<p><i>filename</i></p>
<p>file name</p>
<p><i>filelen</i></p>
<p>the length of file name</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>
