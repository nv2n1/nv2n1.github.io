---
title: "probe::nfs.aop.readpage(3)"
name: "probe-nfs-aop-readpage"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-aop-readpage/"
description: "probe::nfs.aop.readpage – NFS client synchronously reading a page"
---

<p>probe::nfs.aop.readpage – NFS client synchronously reading a page</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.aop.readpage </code></pre><h2>VALUES</h2>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>page_index</i></p>
<p>offset within mapping, can used a page identifier and position identifier in the page frame</p>
<p><i>sb_flag</i></p>
<p>super block flags</p>
<p><i>size</i></p>
<p>number of pages to be read in this execution</p>
<p><i>i_size</i></p>
<p>file length in bytes</p>
<p><i>__page</i></p>
<p>the address of page</p>
<p><i>rsize</i></p>
<p>read size (in bytes)</p>
<p><i>file</i></p>
<p>file argument</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>i_flag</i></p>
<p>file flags</p> <h2>DESCRIPTION</h2>
<p>Read the page over, only fires when a previous async read operation failed</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
