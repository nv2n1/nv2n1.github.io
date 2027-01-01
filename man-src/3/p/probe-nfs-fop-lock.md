---
title: "probe::nfs.fop.lock(3)"
name: "probe-nfs-fop-lock"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-fop-lock/"
description: "probe::nfs.fop.lock – NFS client file lock operation"
---

<p>probe::nfs.fop.lock – NFS client file lock operation</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.fop.lock </code></pre><h2>VALUES</h2>
<p><i>fl_end</i></p>
<p>ending offset of locked region</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>i_mode</i></p>
<p>file type and access rights</p>
<p><i>fl_flag</i></p>
<p>lock flags</p>
<p><i>fl_start</i></p>
<p>starting offset of locked region</p>
<p><i>fl_type</i></p>
<p>lock type</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>cmd</i></p>
<p>cmd arguments</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
