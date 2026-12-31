---
title: "gfs2_jadd(8)"
name: "gfs2_jadd"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfs2_jadd/"
description: "gfs2_jadd – Add journals to a gfs2 filesystem"
---

<p>gfs2_jadd – Add journals to a gfs2 filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>gfs2_jadd [options] &lt;device|mountpoint&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs2_jadd</b> is used to add journals (and a few other per-node files) to a gfs2 filesystem. When this operation is complete, the journal index is updated so that machines mounting the filesystem will see the newly created journals in addition to the existing journals. Machines which are already running in the cluster are unaffected.</p>
<p><b>gfs2_jadd</b> must be run on a mounted filesystem. Adding journals to unmounted filesystems is not supported. <b>gfs2_jadd</b> need only be run on one node in the cluster; the added journals will be visible across the cluster.</p>
<p><b>gfs2_jadd</b> must be run as root. <b>gfs2_jadd</b> only updates the journal index at the end of the process if no error conditions are encountered, otherwise the filesystem is left in its original state.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b> <i>megabytes</i></dt> 
<dd>Initial size of each journal's quota change file</dd> 
<dt><b>-D</b></dt> 
<dd>Print out debugging information about the filesystem layout.</dd> 
<dt><b>-h</b></dt> 
<dd>Prints out a short usage message and exits.</dd> 
<dt><b>-J</b> <i>size</i></dt> 
<dd>The size of the new journals in megabytes. The defaults to 32MB (the minimum size allowed is 8MB). If journals of different sizes are required, <b>gfs2_jadd</b> will need to be run once for each different size of journal.</dd> 
<dt><b>-j</b> <i>number</i></dt> 
<dd>The number of new journals to add.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet. Don't print anything.</dd> 
<dt><b>-V</b></dt> 
<dd>Version. Print version information, then exit.  </dd>
</dl> <h2>NOTES</h2>
<p>The journals added by <b>gfs2_jadd</b> are not guaranteed to be laid out contiguously as they are with <b><a href="/docs/linux/man/8-mkfs-gfs2/">mkfs.gfs2</a>(8)</b>. Therefore it may be beneficial to performance to create the filesystem with the required number of journals instead of adding journals later.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-mkfs-gfs2/">mkfs.gfs2</a>(8) <a href="/docs/linux/man/8-gfs2_grow/">gfs2_grow</a>(8)</p>
