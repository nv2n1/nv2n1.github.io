---
title: "probe::nfs.aop.readpages(3)"
name: "probe-nfs-aop-readpages"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-aop-readpages/"
description: "probe::nfs.aop.readpages – NFS client reading multiple pages"
---

<p>probe::nfs.aop.readpages – NFS client reading multiple pages</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.aop.readpages </code></pre><h2>VALUES</h2>
<p><i>size</i></p>
<p>number of pages attempted to read in this execution</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>rpages</i></p>
<p>read size (in pages)</p>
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
