---
title: "probe::nfsd.commit(3)"
name: "probe-nfsd-commit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-commit/"
description: "probe::nfsd.commit – NFS server committing all pending writes to stable storage"
---

<p>probe::nfsd.commit – NFS server committing all pending writes to stable storage</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.commit </code></pre><h2>VALUES</h2>
<p><i>offset</i></p>
<p>the offset of file</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p>
<p><i>count</i></p>
<p>read bytes</p>
<p><i>flag</i></p>
<p>indicates whether this execution is a sync operation</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>size</i></p>
<p>read bytes</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>
