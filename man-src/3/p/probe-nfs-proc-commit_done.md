---
title: "probe::nfs.proc.commit_done(3)"
name: "probe-nfs-proc-commit_done"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-commit_done/"
description: "probe::nfs.proc.commit_done – NFS client response to a commit RPC task"
---

<p>probe::nfs.proc.commit_done – NFS client response to a commit RPC task</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.commit_done </code></pre><h2>VALUES</h2>
<p><i>status</i></p>
<p>result of last operation</p>
<p><i>count</i></p>
<p>number of bytes committed</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>timestamp</i></p>
<p>V4 timestamp, which is used for lease renewal</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>version</i></p>
<p>NFS version</p>
<p><i>valid</i></p>
<p>fattr-&gt;valid, indicates which fields are valid</p> <h2>DESCRIPTION</h2>
<p>Fires when a reply to a commit RPC task is received or some commit operation error occur (timeout or socket shutdown).</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
