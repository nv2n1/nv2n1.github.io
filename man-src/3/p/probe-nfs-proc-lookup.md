---
title: "probe::nfs.proc.lookup(3)"
name: "probe-nfs-proc-lookup"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-proc-lookup/"
description: "probe::nfs.proc.lookup – NFS client opens/searches a file on server"
---

<p>probe::nfs.proc.lookup – NFS client opens/searches a file on server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.proc.lookup </code></pre><h2>VALUES</h2>
<p><i>prot</i></p>
<p>transfer protocol</p>
<p><i>filename</i></p>
<p>the name of file which client opens/searches on server</p>
<p><i>server_ip</i></p>
<p>IP address of server</p>
<p><i>version</i></p>
<p>NFS version</p>
<p><i>bitmask1</i></p>
<p>V4 bitmask representing the set of attributes supported on this filesystem</p>
<p><i>bitmask0</i></p>
<p>V4 bitmask representing the set of attributes supported on this filesystem</p>
<p><i>name_len</i></p>
<p>the length of file name</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs_proc</i>(3stap)</p>
