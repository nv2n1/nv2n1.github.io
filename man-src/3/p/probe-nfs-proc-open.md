---
title: "probe::nfs.proc.open(3)"
name: "probe-nfs-proc-open"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-open/"
description: "probe::nfs.proc.open – NFS client allocates file read/write context information"
---

<p>probe::nfs.proc.open – NFS client allocates file read/write context information</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.open </code></pre><h2>VALUES</h2>
<p><i>mode</i></p>
<p>file mode</p>
<p><i>version</i></p>
<p>NFS version (the function is used for all NFS version)</p>
<p><i>flag</i></p>
<p>file flag</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>filename</i></p>
<p>file name</p>
<p><i>server_ip</i></p>
<p>IP address of server</p> <h2>DESCRIPTION</h2>
<p>Allocate file read/write context information</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
