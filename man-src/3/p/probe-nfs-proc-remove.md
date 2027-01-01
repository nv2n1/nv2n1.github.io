---
title: "probe::nfs.proc.remove(3)"
name: "probe-nfs-proc-remove"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-remove/"
description: "probe::nfs.proc.remove – NFS client removes a file on server"
---

<p>probe::nfs.proc.remove – NFS client removes a file on server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.remove </code></pre><h2>VALUES</h2>
<p><i>version</i></p>
<p>NFS version (the function is used for all NFS version)</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>filename</i></p>
<p>file name</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>fh</i></p>
<p>file handle of parent dir</p>
<p><i>filelen</i></p>
<p>length of file name</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
