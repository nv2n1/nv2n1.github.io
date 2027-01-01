---
title: "probe::nfs.fop.mmap(3)"
name: "probe-nfs-fop-mmap"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-fop-mmap/"
description: "probe::nfs.fop.mmap – NFS client mmap operation"
---

<p>probe::nfs.fop.mmap – NFS client mmap operation</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.fop.mmap </code></pre><h2>VALUES</h2>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>parent_name</i></p>
<p>parent dir name</p>
<p><i>file_name</i></p>
<p>file name</p>
<p><i>cache_valid</i></p>
<p>cache related bit mask flag</p>
<p><i>vm_end</i></p>
<p>the first byte after end address within vm_mm</p>
<p><i>cache_time</i></p>
<p>when we started read-caching this inode</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>vm_flag</i></p>
<p>vm flags</p>
<p><i>buf</i></p>
<p>the address of buf in user space</p>
<p><i>attrtimeo</i></p>
<p>how long the cached information is assumed to be valid. We need to revalidate the cached attrs for this inode if jiffies - read_cache_jiffies &gt; attrtimeo.</p>
<p><i>vm_start</i></p>
<p>start address within vm_mm</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
