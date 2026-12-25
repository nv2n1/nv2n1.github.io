---
title: "xfs_freeze(8)"
name: "xfs_freeze"
section: "8"
letter: "x"
url: "/docs/linux/man/8-xfs_freeze/"
description: "xfs_freeze – suspend access to an XFS filesystem"
---

<p>xfs_freeze – suspend access to an XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>xfs_freeze [ -f | -u ] mount-point
  
  xfs_freeze -V
  </code></pre><h2>DESCRIPTION</h2>
<p><b>xfs_freeze</b> suspends and resumes access to an XFS filesystem (see <b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5)).</p>
<p><b>xfs_freeze</b> halts new access to the filesystem and creates a stable image on disk. <b>xfs_freeze</b> is intended to be used with volume managers and hardware RAID devices that support the creation of snapshots.</p>
<p>The <i>mount-point</i> argument is the pathname of the directory where the filesystem is mounted. The filesystem must be mounted to be frozen (see <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8)).</p>
<p>The <b>-f</b> flag requests the specified XFS filesystem to be frozen from new modifications. When this is selected, all ongoing transactions in the filesystem are allowed to complete, new write system calls are halted, other calls which modify the filesystem are halted, and all dirty data, metadata, and log information are written to disk. Any process attempting to write to the frozen filesystem will block waiting for the filesystem to be unfrozen.</p>
<p>Note that even after freezing, the on-disk filesystem can contain information on files that are still in the process of unlinking. These files will not be unlinked until the filesystem is unfrozen or a clean mount of the snapshot is complete.</p>
<p>The <b>-u</b> flag is used to un-freeze the filesystem and allow operations to continue. Any filesystem modifications that were blocked by the freeze are unblocked and allowed to complete.</p>
<p>The <b>-V</b> flag prints the version number and exits.</p>
<p>Unless <b>-V</b> is specified, one of <b>-f</b> or <b>-u</b> must be supplied to <b>xfs_freeze</b>.</p> <h2>NOTES</h2>
<p>A copy of a frozen XFS filesystem will usually have the same universally unique identifier (UUID) as the original, and thus may be prevented from being mounted. The XFS <b>nouuid</b> mount option can be used to circumvent this issue.</p>
<p>In Linux kernel version 2.6.29, the interface which XFS uses to freeze and unfreeze was elevated to the VFS, so that this tool can now be used on many other Linux filesystems.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-xfs/">xfs</a></b>(5), <b><a href="/docs/linux/man/8-lvm/">lvm</a></b>(8), <b><a href="/docs/linux/man/8-mount/">mount</a></b>(8).</p>
