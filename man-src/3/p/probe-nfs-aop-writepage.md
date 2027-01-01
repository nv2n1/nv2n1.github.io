---
title: "probe::nfs.aop.writepage(3)"
name: "probe-nfs-aop-writepage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-aop-writepage/"
description: "probe::nfs.aop.writepage – NFS client writing a mapped page to the NFS server"
---

<p>probe::nfs.aop.writepage – NFS client writing a mapped page to the NFS server</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.aop.writepage </code></pre><h2>VALUES</h2>
<p><i>i_size</i></p>
<p>file length in bytes</p>
<p><i>i_flag</i></p>
<p>file flags</p>
<p><i>wsize</i></p>
<p>write size</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>for_kupdate</i></p>
<p>a flag of writeback_control, indicates if it's a kupdate writeback</p>
<p><i>__page</i></p>
<p>the address of page</p>
<p><i>for_reclaim</i></p>
<p>a flag of writeback_control, indicates if it's invoked from the page allocator</p>
<p><i>page_index</i></p>
<p>offset within mapping, can used a page identifier and position identifier in the page frame</p>
<p><i>size</i></p>
<p>number of pages to be written in this execution</p>
<p><i>sb_flag</i></p>
<p>super block flags</p>
<p><i>i_state</i></p>
<p>inode state flags</p>
<p><i>ino</i></p>
<p>inode number</p> <h2>DESCRIPTION</h2>
<p>The priority of wb is decided by the flags <i>for_reclaim</i> and <i>for_kupdate</i>.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
