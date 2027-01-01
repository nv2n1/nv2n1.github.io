---
title: "nilfs-resize(8)"
name: "nilfs-resize"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nilfs-resize/"
description: "nilfs-resize – resize NILFS file system volume size"
---

<p>nilfs-resize – resize NILFS file system volume size</p> <h2>SYNOPSIS</h2>
<pre><code>nilfs-resize [options] device [size]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>nilfs-resize</b> program will resize NILFS2 file systems. It can be used to enlarge or shrink a mounted file system located on <i>device</i>. This feature is only available on the kernel supporting on-line resizing. Resizing for unmounted file systems are not supported at present.</p>
<p>The <i>size</i> parameter specifies the requested new size of the filesystem. The <i>size</i> of the filesystem may never be larger than the size of the partition. Optionally, the <i>size</i> parameter may be suffixed by one of the following units designators: ´s´, ´K´, ´M´, ´G´, or ´T´, for 512 byte sectors, kilobytes, megabytes, gigabytes, or terabytes, respectively. If <i>size</i> parameter is not specified, it will default to the size of the partition.</p>
<p>This program does not manipulate the size of partitions. If you wish to enlarge a filesystem, you must make sure you can expand the size of the underlying partition first. This can be done using <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8) by deleting the partition and recreating it with a larger size or using <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), if you are using the logical volume manager <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8)</p>
<p>If you wish to shrink a nilfs2 partition, first use <b>nilfs-resize</b> to shrink the size of filesystem. Then you may use <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8) to shrink the size of the partition. When shrinking the size of the partition, make sure you do not make it smaller than the new size of the nilfs2 filesystem.</p>
<p>This command is valid only for mounted NILFS2 file systems, and will fail if the <i>device</i> has no active mounts.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-y</b>, <b>--yes</b>, <b>--assume-yes</b></dt> 
<dd>Assume Yes to all queries and do not prompt.</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display help message and exit.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>Display version and exit.</dd>
</dl> <h2>AUTHOR</h2>
<p>Ryusuke Konishi &lt;konishi.ryusuke@gmail.com&gt;</p> <h2>AVAILABILITY</h2>
<p><b>nilfs-resize</b> is part of the nilfs-utils package and is available from https://nilfs.sourceforge.io.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-nilfs/">nilfs</a></b>(8), <b>nilfs-tune</b>(8), <b><a href="/docs/linux/man/8-fdisk/">fdisk</a></b>(8), <b><a href="/docs/linux/man/8-lvextend/">lvextend</a></b>(8), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8).</p>
