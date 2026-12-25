---
title: "xfs_growfs(8)"
name: "xfs_growfs"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_growfs/"
description: "xfs_growfs – expand an XFS filesystem"
---

<p>xfs_growfs – expand an XFS filesystem</p> <h2>SYNOPSIS</h2>
<p>xfs_growfs [ -dilnrx ] [ -D size ] [ -e rtextsize ] [ -L size ] [ -m maxpct ] [ -t mtab ] [ -R size ] [ mount-point | block-device ]</p><p>xfs_growfs -V</p><h2>DESCRIPTION</h2>
<p><b>xfs_growfs</b> expands an existing XFS filesystem (see <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5)). The <i>mount-point</i> argument is the pathname of the directory where the filesystem is mounted. The <i>block-device</i> argument is the device name of a mounted XFS filesystem. The filesystem must be mounted to be grown (see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)). The existing contents of the filesystem are undisturbed, and the added space becomes available for additional file storage.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-d | -D </b><i>size</i></dt> 
<dd>Specifies that the data section of the filesystem should be resized. If the <b>-D</b> <i>size</i> option is given, the data section is changed to that <i>size</i>, otherwise the data section is grown to the largest size possible with the <b>-d</b> option. The size is expressed in filesystem blocks. A filesystem with only 1 AG cannot be shrunk further, and a filesystem cannot be shrunk to the point where it would only have 1 AG. <b>[NOTE: Only shrinking the last AG without removing it is implemented]</b></dd> 
<dt><b>-e</b></dt> 
<dd>Allows the real-time extent size to be specified. In <b>mkfs.xfs</b>(8) this is specified with <b>-r extsize=</b><i>nnnn</i>.</dd> 
<dt><b>-i</b></dt> 
<dd>The new log is an internal log (inside the data section). <b>[NOTE: This option is not implemented]</b></dd> 
<dt><b>-l | -L </b><i>size</i></dt> 
<dd>Specifies that the log section of the filesystem should be grown, shrunk, or moved. If the <b>-L</b> <i>size</i> option is given, the log section is changed to be that <i>size</i>, if possible. The size is expressed in filesystem blocks. The size of an internal log must be smaller than the size of an allocation group (this value is printed at <b><a href="/docs/linux/man/8-mkfs/">mkfs</a></b>(8) time). If neither <b>-i</b> nor <b>-x</b> is given with <b>-l</b>, the log continues to be internal or external as it was before. <b>[NOTE: These options are not implemented]</b></dd> 
<dt><b>-m</b></dt> 
<dd>Specify a new value for the maximum percentage of space in the filesystem that can be allocated as inodes. In <b>mkfs.xfs</b>(8) this is specified with <b>-i maxpct=</b><i>nn</i>.</dd> 
<dt><b>-n</b></dt> 
<dd>Specifies that no change to the filesystem is to be made. The filesystem geometry is printed, and argument checking is performed, but no growth occurs. <b>See output examples below.</b></dd> 
<dt><b>-r | -R </b><i>size</i></dt> 
<dd>Specifies that the real-time section of the filesystem should be grown. If the <b>-R</b> <i>size</i> option is given, the real-time section is grown to that size, otherwise the real-time section is grown to the largest size possible with the <b>-r</b> option. The size is expressed in filesystem blocks. The filesystem does not need to have contained a real-time section before the <b>xfs_growfs</b> operation.</dd> 
<dt><b>-t</b></dt> 
<dd>Specifies an alternate mount table file (default is <i>/proc/mounts</i> if it exists, else <i>/etc/mtab</i>). This is used when working with filesystems mounted without writing to <i>/etc/mtab</i> file - refer to <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8) for further details.</dd> 
<dt><b>-V</b></dt> 
<dd>Prints the version number and exits. The <i>mount-point</i> argument is not required with <b>-V</b>.</dd>
</dl>
<p><b>xfs_growfs</b> is most often used in conjunction with logical volumes (see <b><a href="/docs/linux/man/4-md/">md</a></b>(4) and <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8) on Linux). However, it can also be used on a regular disk partition, for example if a partition has been enlarged while retaining the same starting block.</p> <h2>PRACTICAL USE</h2>
<p>Filesystems normally occupy all of the space on the device where they reside. In order to grow a filesystem, it is necessary to provide added space for it to occupy. Therefore there must be at least one spare new disk partition available. Adding the space is often done through the use of a logical volume manager.</p> <h2>SEE ALSO</h2>
<p><b>mkfs.xfs</b>(8), <b><a href="/docs/linux/man/8-xfs_info/">xfs_info</a></b>(8), <b><a href="/docs/linux/man/4-md/">md</a></b>(4), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
