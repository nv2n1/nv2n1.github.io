---
title: "probe::nfs.proc.release(3)"
name: "probe-nfs-proc-release"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-release/"
description: "probe::nfs.proc.release – NFS client releases file read/write context information"
---

<p>probe::nfs.proc.release – NFS client releases file read/write context information</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.release </code></pre><h2>VALUES</h2>
<p><i>flag</i></p>
<p>file flag</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>filename</i></p>
<p>file name</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>mode</i></p>
<p>file mode</p>
<p><i>version</i></p>
<p>NFS version (the function is used for all NFS version)</p> <h2>DESCRIPTION</h2>
<p>Release file read/write context information</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
