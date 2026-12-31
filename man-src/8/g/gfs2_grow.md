---
title: "gfs2_grow(8)"
name: "gfs2_grow"
section: "8"
letter: "g"
url: "/docs/linux/man/8-gfs2_grow/"
description: "gfs2_grow – Expand a GFS2 filesystem"
---

<p>gfs2_grow – Expand a GFS2 filesystem</p>
 <h2>SYNOPSIS</h2>
<pre><code>gfs2_grow [OPTION]... &lt;DEVICE|MOUNTPOINT&gt;...</code></pre><h2>DESCRIPTION</h2>
<p><b>gfs2_grow</b> expands a GFS2 filesystem after the device upon which the filesystem resides has also been expanded. <b>gfs2_grow</b> expands the GFS2 filesystem to utilize any unused space between the current end of the filesystem and the end of the block device. When this operation is complete, the resource group index for the filesystem is updated so that all nodes in the cluster can use the extra storage space that has been added.</p>
<p>See <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a>(8)</b> for the procedure to extend and refresh the logical volume prior to running <b>gfs2_grow</b>.</p>
<p>The <i>DEVICE</i> or <i>MOUNTPOINT</i> arguments must be paths to mounted filesystems; expansion of unmounted filesystems is not supported. <b>gfs2_grow</b> need only be run on one node in the cluster. The other nodes will see the expansion has occurred and automatically start to use the newly available space.</p>
<p><b>gfs2_grow</b> must be run as the superuser. When the filesystem cannot be resized due to detected errors, <b>gfs2_grow</b> will leave the filesystem in a consistent state.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-D</b></dt> 
<dd>Print out debugging information about the filesystem layout.</dd> 
<dt><b>-h</b></dt> 
<dd>Prints out a short usage message and exits.</dd> 
<dt><b>-q</b></dt> 
<dd>Be quiet. Don't print anything.</dd> 
<dt><b>-K</b></dt> 
<dd>Do not attempt to discard the block device contents. Issuing discards to the device allows some solid state devices and sparse or thin-provisioned storage devices to optimise free space. Other devices may emulate this behaviour by zeroing the device contents, which can be a slow process.</dd> 
<dt><b>-T</b></dt> 
<dd>Test. Do all calculations, but do not write any data to the disk and do not expand the filesystem. This is used to discover what the tool would have done were it run without this flag. This option can be used to display the current state of a mounted GFS2 filesystem.</dd> 
<dt><b>-V</b></dt> 
<dd>Version. Print out version information, then exit.  </dd>
</dl> <h2>NOTES</h2>
<p>Shrinking GFS2 filesystems is currently unsupported.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mkfs-gfs2/">mkfs.gfs2</a>(8)</b> <b><a href="/docs/linux/man/8-gfs2_jadd/">gfs2_jadd</a>(8)</b> <b><a href="/docs/linux/man/8-lvextend/">lvextend</a>(8)</b> <b><a href="/docs/linux/man/8-lvmlockd/">lvmlockd</a>(8)</b></p>
