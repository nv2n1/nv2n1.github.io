---
title: "probe::nfs.fop.read(3)"
name: "probe-nfs-fop-read"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-fop-read/"
description: "probe::nfs.fop.read – NFS client read operation"
---

<p>probe::nfs.fop.read – NFS client read operation</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.fop.read </code></pre><h2>VALUES</h2>
<p><i>devname</i></p>
<p>block device name</p> <h2>DESCRIPTION</h2>
<p>SystemTap uses the vfs.do_sync_read probe to implement this probe and as a result will get operations other than the NFS client read operations.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
