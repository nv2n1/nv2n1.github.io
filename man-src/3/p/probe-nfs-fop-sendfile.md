---
title: "probe::nfs.fop.sendfile(3)"
name: "probe-nfs-fop-sendfile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-nfs-fop-sendfile/"
description: "probe::nfs.fop.sendfile – NFS client send file operation"
---

<p>probe::nfs.fop.sendfile – NFS client send file operation</p> <h2>SYNOPSIS</h2>
<pre><code>nfs.fop.sendfile </code></pre><h2>VALUES</h2>
<p><i>cache_time</i></p>
<p>when we started read-caching this inode</p>
<p><i>ino</i></p>
<p>inode number</p>
<p><i>attrtimeo</i></p>
<p>how long the cached information is assumed to be valid. We need to revalidate the cached attrs for this inode if jiffies - read_cache_jiffies &gt; attrtimeo.</p>
<p><i>dev</i></p>
<p>device identifier</p>
<p><i>count</i></p>
<p>read bytes</p>
<p><i>ppos</i></p>
<p>current position of file</p>
<p><i>cache_valid</i></p>
<p>cache related bit mask flag</p> <h2>SEE ALSO0</h2>
<p><i>tapset::nfs</i>(3stap)</p>
