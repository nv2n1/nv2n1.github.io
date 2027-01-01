---
title: "probe::nfs.fop.aio_read(3)"
name: "probe-nfs-fop-aio_read"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-fop-aio_read/"
description: "probe::nfs.fop.aio_read – NFS client aio_read file operation"
---

<p>probe::nfs.fop.aio_read – NFS client aio_read file operation</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.fop.aio_read </code></pre><h2>VALUES</h2>
<p><i>buf</i></p>
<p>the address of buf in user space</p>
<p><i>attrtimeo</i></p>
<p>how long the cached information is assumed to be valid. We need to revalidate the cached attrs for this inode if jiffies - read_cache_jiffies &gt; attrtimeo.</p>
<p><i>cache_valid</i></p>
<p>cache related bit mask flag</p>
<p><i>count</i></p>
<p>read bytes</p>
<p><i>file_name</i></p>
<p>file name</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>pos</i></p>
<p>current position of file</p>
<p><i>cache_time</i></p>
<p>when we started read-caching this inode</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>parent_name</i></p>
<p>parent dir name</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
