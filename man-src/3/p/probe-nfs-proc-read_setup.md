---
title: "probe::nfs.proc.read_setup(3)"
name: "probe-nfs-proc-read_setup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-read_setup/"
description: "probe::nfs.proc.read_setup – NFS client setting up a read RPC task"
---

<p>probe::nfs.proc.read_setup – NFS client setting up a read RPC task</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.read_setup </code></pre><h2>VALUES</h2>
<p><i>version</i></p>
<p>NFS version</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>offset</i></p>
<p>the file offset</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>size</i></p>
<p>read bytes in this execution</p>
<p><i>count</i></p>
<p>read bytes in this execution</p> <h2>DESCRIPTION</h2>
<p>The read_setup function is used to setup a read RPC task. It is not doing the actual read operation.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
