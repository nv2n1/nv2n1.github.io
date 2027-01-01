---
title: "probe::nfs.proc.read(3)"
name: "probe-nfs-proc-read"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-read/"
description: "probe::nfs.proc.read – NFS client synchronously reads file from server"
---

<p>probe::nfs.proc.read – NFS client synchronously reads file from server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.read </code></pre><h2>VALUES</h2>
<p><i>flags</i></p>
<p>used to set task-&gt;tk_flags in rpc_init_task function</p>
<p><i>version</i></p>
<p>NFS version</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>offset</i></p>
<p>the file offset</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>count</i></p>
<p>read bytes in this execution</p> <h2>DESCRIPTION</h2>
<p>All the nfs.proc.read kernel functions were removed in kernel commit 8e0969 in December 2006, so these probes do not exist on Linux 2.6.21 and newer kernels.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
