---
title: "probe::nfs.proc.create(3)"
name: "probe-nfs-proc-create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-create/"
description: "probe::nfs.proc.create – NFS client creating file on server"
---

<p>probe::nfs.proc.create – NFS client creating file on server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.create </code></pre><h2>VALUES</h2>
<p><i>version</i></p>
<p>NFS version (the function is used for all NFS version)</p>
<p><i>filelen</i></p>
<p>length of file name</p>
<p><i>flag</i></p>
<p>indicates create mode (only for NFSv3 and NFSv4)</p>
<p><i>filename</i></p>
<p>file name</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>fh</i></p>
<p>file handle of parent dir</p>
<p><i>server_ip</i></p>
<p>IP address of server</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
