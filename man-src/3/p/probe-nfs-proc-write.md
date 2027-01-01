---
title: "probe::nfs.proc.write(3)"
name: "probe-nfs-proc-write"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-write/"
description: "probe::nfs.proc.write – NFS client synchronously writes file to server"
---

<p>probe::nfs.proc.write – NFS client synchronously writes file to server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.write </code></pre><h2>VALUES</h2>
<p><i>size</i></p>
<p>read bytes in this execution</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>offset</i></p>
<p>the file offset</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>bitmask1</i></p>
<p>V4 bitmask representing the set of attributes supported on this filesystem</p>
<p><i>bitmask0</i></p>
<p>V4 bitmask representing the set of attributes supported on this filesystem</p>
<p><i>flags</i></p>
<p>used to set task-&gt;tk_flags in rpc_init_task function</p>
<p><i>version</i></p>
<p>NFS version</p> <h2>DESCRIPTION</h2>
<p>All the nfs.proc.write kernel functions were removed in kernel commit 200baa in December 2006, so these probes do not exist on Linux 2.6.21 and newer kernels.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
