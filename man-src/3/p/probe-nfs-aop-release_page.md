---
title: "probe::nfs.aop.release_page(3)"
name: "probe-nfs-aop-release_page"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-aop-release_page/"
description: "probe::nfs.aop.release_page – NFS client releasing page"
---

<p>probe::nfs.aop.release_page – NFS client releasing page</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.aop.release_page </code></pre><h2>VALUES</h2>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>page_index</i></p>
<p>offset within mapping, can used a page identifier and position identifier in the page frame</p>
<p><i>size</i></p>
<p>release pages</p>
<p><i>__page</i></p>
<p>the address of page</p>
<p><i>dev</i></p>
<p>device identifier</p> <h2>DESCRIPTION</h2>
<p>Fires when do a release operation on NFS.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
