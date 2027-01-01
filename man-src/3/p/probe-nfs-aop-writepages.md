---
title: "probe::nfs.aop.writepages(3)"
name: "probe-nfs-aop-writepages"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-aop-writepages/"
description: "probe::nfs.aop.writepages – NFS client writing several dirty pages to the NFS server"
---

<p>probe::nfs.aop.writepages – NFS client writing several dirty pages to the NFS server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.aop.writepages </code></pre><h2>VALUES</h2>
<p><i>for_reclaim</i></p>
<p>a flag of writeback_control, indicates if it's invoked from the page allocator</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>wsize</i></p>
<p>write size</p>
<p><i>for_kupdate</i></p>
<p>a flag of writeback_control, indicates if it's a kupdate writeback</p>
<p><i>nr_to_write</i></p>
<p>number of pages attempted to be written in this execution</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>size</i></p>
<p>number of pages attempted to be written in this execution</p>
<p><i>wpages</i></p>
<p>write size (in pages)</p> <h2>DESCRIPTION</h2>
<p>The priority of wb is decided by the flags <i>for_reclaim</i> and <i>for_kupdate</i>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
