---
title: "probe::nfs.proc.write_setup(3)"
name: "probe-nfs-proc-write_setup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-write_setup/"
description: "probe::nfs.proc.write_setup – NFS client setting up a write RPC task"
---

<p>probe::nfs.proc.write_setup – NFS client setting up a write RPC task</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.write_setup </code></pre><h2>VALUES</h2>
<p><i>size</i></p>
<p>bytes written in this execution</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>offset</i></p>
<p>the file offset</p>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>count</i></p>
<p>bytes written in this execution</p>
<p><i>bitmask0</i></p>
<p>V4 bitmask representing the set of attributes supported on this filesystem</p>
<p><i>bitmask1</i></p>
<p>V4 bitmask representing the set of attributes supported on this filesystem</p>
<p><i>how</i></p>
<p>used to set args.stable. The stable value could be: NFS_UNSTABLE,NFS_DATA_SYNC,NFS_FILE_SYNC (in nfs.proc3.write_setup and nfs.proc4.write_setup)</p>
<p><i>version</i></p>
<p>NFS version</p> <h2>DESCRIPTION</h2>
<p>The write_setup function is used to setup a write RPC task. It is not doing the actual write operation.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
