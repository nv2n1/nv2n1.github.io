---
title: "probe::nfs.fop.aio_write(3)"
name: "probe-nfs-fop-aio_write"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-fop-aio_write/"
description: "probe::nfs.fop.aio_write – NFS client aio_write file operation"
---

<p>probe::nfs.fop.aio_write – NFS client aio_write file operation</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.fop.aio_write </code></pre><h2>VALUES</h2>
<p><i>count</i></p>
<p>read bytes</p>
<p><i>file_name</i></p>
<p>file name</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>pos</i></p>
<p>offset of the file</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>parent_name</i></p>
<p>parent dir name</p>
<p><i>buf</i></p>
<p>the address of buf in user space</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
