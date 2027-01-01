---
title: "probe::nfs.proc.rename_setup(3)"
name: "probe-nfs-proc-rename_setup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-rename_setup/"
description: "probe::nfs.proc.rename_setup – NFS client setting up a rename RPC task"
---

<p>probe::nfs.proc.rename_setup – NFS client setting up a rename RPC task</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.rename_setup </code></pre><h2>VALUES</h2>
<p><i>version</i></p>
<p>NFS version</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>fh</i></p>
<p>file handle of parent dir</p> <h2>DESCRIPTION</h2>
<p>The rename_setup function is used to setup a rename RPC task. Is is not doing the actual rename operation.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
