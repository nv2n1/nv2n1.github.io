---
title: "probe::nfs.fop.llseek(3)"
name: "probe-nfs-fop-llseek"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-fop-llseek/"
description: "probe::nfs.fop.llseek – NFS client llseek operation"
---

<p>probe::nfs.fop.llseek – NFS client llseek operation</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.fop.llseek </code></pre><h2>VALUES</h2>
<p><i>whence</i></p>
<p>the position to seek from</p>
<p><i>offset</i></p>
<p>the offset of the file will be repositioned</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>whence_str</i></p>
<p>symbolic string representation of the position to seek from</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
