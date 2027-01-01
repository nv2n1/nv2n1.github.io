---
title: "probe::nfs.proc.rename_done(3)"
name: "probe-nfs-proc-rename_done"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-rename_done/"
description: "probe::nfs.proc.rename_done – NFS client response to a rename RPC task"
---

<p>probe::nfs.proc.rename_done – NFS client response to a rename RPC task</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.rename_done </code></pre><h2>VALUES</h2>
<p><i>version</i></p>
<p>NFS version</p>
<p><i>new_fh</i></p>
<p>file handle of new parent dir</p>
<p><i>timestamp</i></p>
<p>V4 timestamp, which is used for lease renewal</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>status</i></p>
<p>result of last operation</p>
<p><i>old_fh</i></p>
<p>file handle of old parent dir</p> <h2>DESCRIPTION</h2>
<p>Fires when a reply to a rename RPC task is received or some rename error occurs (timeout or socket shutdown).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
