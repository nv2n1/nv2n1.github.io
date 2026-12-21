---
title: "fsfreeze(8)"
name: "fsfreeze"
section: "8"
letter: "f"
url: "/docs/linux/man/8-fsfreeze/"
description: "fsfreeze – suspend access to a filesystem (Ext3/4, ReiserFS, JFS, XFS)"
---

<p>fsfreeze – suspend access to a filesystem (Ext3/4, ReiserFS, JFS, XFS)</p> <h2>SYNOPSIS</h2>
<pre><code>fsfreeze --freeze|--unfreeze
    mountpoint</code></pre><h2>DESCRIPTION</h2>
<p><b>fsfreeze</b> suspends or resumes access to a filesystem.</p>
<p><b>fsfreeze</b> halts any new access to the filesystem and creates a stable image on disk. <b>fsfreeze</b> is intended to be used with hardware RAID devices that support the creation of snapshots.</p>
<p><b>fsfreeze</b> is unnecessary for <b>device-mapper</b> devices. The device-mapper (and LVM) automatically freezes a filesystem on the device when a snapshot creation is requested. For more details see the <b><a href="/docs/linux/man/8-dmsetup/">dmsetup</a></b>(8) man page.</p>
<p>The <i>mountpoint</i> argument is the pathname of the directory where the filesystem is mounted. The filesystem must be mounted to be frozen (see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)).</p>
<p>Note that access-time updates are also suspended if the filesystem is mounted with the traditional atime behavior (mount option <b>strictatime</b>, for more details see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)).</p> <h2>OPTIONS</h2>
<p><b>-f</b>, <b>--freeze</b></p>
<p>This option requests the specified filesystem to be frozen from new modifications. When this is selected, all ongoing transactions in the filesystem are allowed to complete, new <b><a href="/docs/linux/man/2-write/">write</a></b>(2) system calls are halted, other calls which modify the filesystem are halted, and all dirty data, metadata, and log information are written to disk. Any process attempting to write to the frozen filesystem will block waiting for the filesystem to be unfrozen.</p><p>Note that even after freezing, the on-disk filesystem can contain information on files that are still in the process of unlinking. These files will not be unlinked until the filesystem is unfrozen or a clean mount of the snapshot is complete.</p> <p><b>-u</b>, <b>--unfreeze</b></p>
<p>This option is used to un-freeze the filesystem and allow operations to continue. Any filesystem modifications that were blocked by the freeze are unblocked and allowed to complete.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>FILESYSTEM SUPPORT</h2>
<p>This command will work only if filesystem supports has support for freezing. List of these filesystems include (2016-12-18) <b>btrfs</b>, <b>ext2/3/4</b>, <b>f2fs</b>, <b>jfs</b>, <b>nilfs2</b>, <b>reiserfs</b>, and <b>xfs</b>. Previous list may be incomplete, as more filesystems get support. If in doubt easiest way to know if a filesystem has support is create a small loopback mount and test freezing it.</p> <h2>NOTES</h2>
<p>This man page is based on <b><a href="/docs/linux/man/8-xfs_freeze/">xfs_freeze</a></b>(8).</p> <h2>AUTHORS</h2>
<p>Written by Hajime Taira.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>fsfreeze</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
