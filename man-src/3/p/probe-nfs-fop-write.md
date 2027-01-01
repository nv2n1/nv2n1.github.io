---
title: "probe::nfs.fop.write(3)"
name: "probe-nfs-fop-write"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-fop-write/"
description: "probe::nfs.fop.write – NFS client write operation"
---

<p>probe::nfs.fop.write – NFS client write operation</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.fop.write </code></pre><h2>VALUES</h2>
<p><i>devname</i></p>
<p>block device name</p> <h2>DESCRIPTION</h2>
<p>SystemTap uses the vfs.do_sync_write probe to implement this probe and as a result will get operations other than the NFS client write operations.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
