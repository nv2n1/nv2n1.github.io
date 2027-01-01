---
title: "ioctl_xfs_fsinumbers(2)"
name: "ioctl_xfs_fsinumbers"
section: "2"
letter: "i"
url: "/docs/linux/man/2-ioctl_xfs_fsinumbers/"
description: "ioctl_xfs_fsinumbers – extract a list of valid inode numbers from an XFS filesystem"
---

<p>ioctl_xfs_fsinumbers – extract a list of valid inode numbers from an XFS filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;xfs/xfs_fs.h&gt;
int ioctl(int fd, XFS_IOC_FSINUMBERS, struct xfs_fsop_bulkreq *arg);</code></pre><h2>DESCRIPTION</h2>
<p>Queries inode allocation information from an XFS filesystem. It is intended to be called iteratively to obtain the entire set of inodes. These ioctls use <b>struct xfs_fsop_bulkreq</b> to set up a bulk transfer with the kernel:</p>

<pre>struct xfs_fsop_bulkreq {
	__u64   *lastip;
	__s32   count;
	void    *ubuffer;
	__s32   *ocount;
};</pre><p><i>lastip</i> points to a value that will receive the number of the &quot;last inode.&quot; This should be set to one less than the number of the first inode for which the caller wants information, or zero to start with the first inode in the filesystem. After the call, this value will be set to the number of the last inode for which information is supplied. This field will not be updated if <i>ocount</i> is NULL.</p>
<p><i>count</i> is the number of elements in the <b>ubuffer</b> array and therefore the number of inode groups for which to return allocation information.</p>
<p><i>ocount</i> points to a value that will receive the number of records returned. An output value of zero means that there are no more inode groups left to enumerate. If this value is NULL, then neither <i>ocount</i> nor <i>lastip</i> will be updated.</p>
<p><i>ubuffer</i> points to a memory buffer where inode group information will be copied. This buffer must be an array of <b>struct xfs_inogrp</b> which is described below. The array must have at least <i>count</i> elements.</p>

<pre>struct xfs_inogrp {
	__u64   xi_startino;
	__s32   xi_alloccount;
	__u64   xi_allocmask;
}</pre><p>This structure describes inode usage information for a group of 64 consecutive inode numbers. The fields are as follows:</p>
<p><i>xi_startino</i> is the first inode number of this group.</p>
<p><i>xi_alloccount</i> is the number of bits that are set in <i>xi_allocmask</i>. This is the number of inodes allocated in this group.</p>
<p><i>xi_allocmask</i> is a bitmask of inodes that are allocated in this inode group. The bitmask is 64 bits long, and the least significant bit corresponds to inode <b>xi_startino</b>.</p> <h2>RETURN VALUE</h2>
<p>On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>Error codes can be one of, but are not limited to, the following:</p>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>The kernel was not able to copy into the userspace buffer.</dd> 
<dt><b>EFSBADCRC</b></dt> 
<dd>Metadata checksum validation failed while performing the query.</dd> 
<dt><b>EFSCORRUPTED</b></dt> 
<dd>Metadata corruption was encountered while performing the query.</dd> 
<dt><b>EINVAL</b></dt> 
<dd>One of the arguments was not valid.</dd> 
<dt><b>EIO</b></dt> 
<dd>An I/O error was encountered while performing the query.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>There was insufficient memory to perform the query.</dd>
</dl> <h2>CONFORMING TO</h2>
<p>This API is specific to XFS filesystem on the Linux kernel.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-ioctl/">ioctl</a></b>(2)</p>
