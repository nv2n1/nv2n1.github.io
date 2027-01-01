---
title: "probe::nfsd.proc.create(3)"
name: "probe-nfsd-proc-create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfsd-proc-create/"
description: "probe::nfsd.proc.create – NFS server creating a file for client"
---

<p>probe::nfsd.proc.create – NFS server creating a file for client</p> <h2>SYNOPSIS</h2>
<pre><code>nfsd.proc.create </code></pre><h2>VALUES</h2>
<p><i>filelen</i></p>
<p>length of file name</p>
<p><i>proto</i></p>
<p>transfer protocol</p>
<p><i>fh</i></p>
<p>file handle (the first part is the length of the file handle)</p>
<p><i>client_ip</i></p>
<p>the ip address of client</p>
<p><i>version</i></p>
<p>nfs version</p>
<p><i>uid</i></p>
<p>requester's user id</p>
<p><i>filename</i></p>
<p>file name</p>
<p><i>gid</i></p>
<p>requester's group id</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfsd</i>(3stap)</p>
