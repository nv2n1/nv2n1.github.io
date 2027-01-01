---
title: "probe::nfs.aop.readahead(3)"
name: "probe-nfs-aop-readahead"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-aop-readahead/"
description: "probe::nfs.aop.readahead – NFS client reading multiple pages"
---

<p>probe::nfs.aop.readahead – NFS client reading multiple pages</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.aop.readahead </code></pre><h2>VALUES</h2>
<p><i>rpages</i></p>
<p>read size (in pages)</p>
<p><i>size</i></p>
<p>number of pages attempted to read in this execution</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>rsize</i></p>
<p>read size (in bytes)</p>
<p><i>nr_pages</i></p>
<p>number of pages attempted to read in this execution</p>
<p><i>file</i></p>
<p>filp argument</p> <h2>DESCRIPTION</h2>
<p>Fires when in readahead way, read several pages once</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
