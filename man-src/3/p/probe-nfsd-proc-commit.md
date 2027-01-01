---
title: "probe::nfsd.proc.commit(3)"
name: "probe-nfsd-proc-commit"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-proc-commit/"
description: "probe::nfsd.proc.commit – NFS server performing a commit operation for client"
---

<p>probe::nfsd.proc.commit – NFS server performing a commit operation for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.proc.commit </code></pre><h2>VALUES</h2>
<p><i>offset</i></p>
<p>the offset of file</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p>
<p><i>count</i></p>
<p>read bytes</p>
<p><i>proto</i></p>
<p>transfer protocol</p>
<p><i>uid</i></p>
<p>requester's user id</p>
<p><i>version</i></p>
<p>nfs version</p>
<p><i>gid</i></p>
<p>requester's group id</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>size</i></p>
<p>read bytes</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>
