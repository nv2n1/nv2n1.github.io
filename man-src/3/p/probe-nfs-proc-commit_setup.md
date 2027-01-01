---
title: "probe::nfs.proc.commit_setup(3)"
name: "probe-nfs-proc-commit_setup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-commit_setup/"
description: "probe::nfs.proc.commit_setup – NFS client setting up a commit RPC task"
---

<p>probe::nfs.proc.commit_setup – NFS client setting up a commit RPC task</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.commit_setup </code></pre><h2>VALUES</h2>
<p><i>version</i></p>
<p>NFS version</p>
<p><i>bitmask0</i></p>
<p>V4 bitmask representing the set of attributes supported on this filesystem</p>
<p><i>bitmask1</i></p>
<p>V4 bitmask representing the set of attributes supported on this filesystem</p>
<p><i>count</i></p>
<p>bytes in this commit</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>size</i></p>
<p>bytes in this commit</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>offset</i></p>
<p>the file offset</p> <h2>DESCRIPTION</h2>
<p>The commit_setup function is used to setup a commit RPC task. Is is not doing the actual commit operation. It does not exist in NFSv2.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
