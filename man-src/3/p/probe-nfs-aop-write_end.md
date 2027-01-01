---
title: "probe::nfs.aop.write_end(3)"
name: "probe-nfs-aop-write_end"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-aop-write_end/"
description: "probe::nfs.aop.write_end – NFS client complete writing data"
---

<p>probe::nfs.aop.write_end – NFS client complete writing data</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.aop.write_end </code></pre><h2>VALUES</h2>
<p><i>i_flag</i></p>
<p>file flags</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>__page</i></p>
<p>the address of page</p>
<p><i>to</i></p>
<p>end address of this write operation</p>
<p><i>i_size</i></p>
<p>file length in bytes</p>
<p><i>sb_flag</i></p>
<p>super block flags</p>
<p><i>size</i></p>
<p>write bytes</p>
<p><i>page_index</i></p>
<p>offset within mapping, can used a page identifier and position identifier in the page frame</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>offset</i></p>
<p>start address of this write operation</p> <h2>DESCRIPTION</h2>
<p>Fires when do a write operation on nfs, often after prepare_write</p>
<p>Update and possibly write a cached page of an NFS file.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
